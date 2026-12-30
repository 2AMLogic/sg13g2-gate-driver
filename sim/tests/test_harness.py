"""PDK-free tests: no PDK, OSDI binary or ngspice is needed.

    python3 -m unittest discover -s sim/tests -t sim
"""

from __future__ import annotations

import itertools
import json
import tempfile
import unittest
from pathlib import Path
from subprocess import CompletedProcess
from unittest import mock

from harness import osdi, pdk as pdk_mod, runner, soa, toolchain
from harness.corners import build_grid, resolve_corners, supply_points
from harness.pdk import Pdk
from harness.testbench import load

SIM = Path(__file__).resolve().parent.parent

FRAGMENT = """* fixture: one HV and one LV device
XHV hd hg 0 0 sg13_hv_nmos w=1u l=0.6u
XLV ld lg 0 0 sg13_lv_nmos w=1u l=0.13u
"""
NODES = ["hd", "hg", "ld", "lg"]
BOUNDS = {
    model: {pair: {"max_v": volts, "basis": "test fixture"} for pair in ("vgs", "vds")}
    for model, volts in (("sg13_hv_nmos", 3.3), ("sg13_lv_nmos", 1.65))
}
CLEAN = {"hd": 3.0, "hg": 3.0, "ld": 1.2, "lg": 1.2}


def fake_pdk(root="/pdk") -> Pdk:
    return Pdk(
        name="sg13g2", path=Path(root), variant="ihp-sg13g2", source="fixture",
        model_libs_rel=("cornerMOShv.lib", "cornerMOSlv.lib"), osdi_rel=("psp103.osdi",),
    )


def make_tb(root: Path, **overrides):
    directory = root / "fixture" / "testbench"
    directory.mkdir(parents=True)
    manifest = {
        "netlist": "f.spice", "analyses": ["tran 1n 2n"], "measure": {"x": "1"},
        "checks": {"x": {"max": 2}}, "soa": {"bounds": BOUNDS}, **overrides,
    }
    (directory / "tb.json").write_text(json.dumps(manifest))
    (directory / "f.spice").write_text(FRAGMENT)
    return load(directory)


def wave_text(samples: list[dict], times=(0.0, 1e-9, 2e-9)) -> str:
    """``wrdata`` layout: (scale, value) for time, then for each node."""
    rows = []
    for t, volts in zip(times, samples):
        values = [t] + [volts[n] for n in NODES]
        rows.append(" ".join(f"{t!r} {v!r}" for v in values))
    return "\n".join(rows) + "\n"


class VerdictTests(unittest.TestCase):
    """The harness verdict (``run_point``) over planted waveforms."""

    def run_point(self, wave: str | None):
        with tempfile.TemporaryDirectory() as tmp:
            tb = make_tb(Path(tmp))
            point = build_grid(resolve_corners(["tt"]), [27], [3.0])[0]

            def ngspice(argv, cwd, **_):
                if wave is not None:
                    (Path(cwd) / f"{point.corner_id}.wave").write_text(wave)
                return CompletedProcess(argv, 0, "m_x = 1.0\n", "")

            with mock.patch.object(runner.subprocess, "run", ngspice):
                return runner.run_point(tb, fake_pdk(), point, Path(tmp) / "work")

    def test_clean_control(self):
        result = self.run_point(wave_text([CLEAN] * 3))
        self.assertEqual(result.status, "ok", result.message)
        statuses = {(r["device"], r["pair"]): r["status"] for r in result.soa["results"]}
        self.assertEqual(len(statuses), 12)
        self.assertEqual(statuses["xhv", "vgs"], "PASS")
        self.assertEqual(statuses["xhv", "vgd"], "UNCHECKED")

    def test_planted_faults(self):
        # One middle-sample excursion each; gate faults leave vds clean.
        cases = [
            ("xhv", "vgs", {"hg": 3.4}, 3.4, 3.3),
            ("xhv", "vds", {"hd": 3.5}, 3.5, 3.3),
            ("xlv", "vgs", {"lg": 1.7}, 1.7, 1.65),
            ("xlv", "vds", {"ld": 1.8}, 1.8, 1.65),
        ]
        for device, pair, fault, peak, bound in cases:
            with self.subTest(device=device, pair=pair):
                result = self.run_point(wave_text([CLEAN, {**CLEAN, **fault}, CLEAN]))
                self.assertEqual(result.status, "failed")
                bad = [r for r in result.soa["results"] if r["status"] == "FAIL"]
                self.assertEqual([(r["device"], r["pair"]) for r in bad], [(device, pair)])
                self.assertAlmostEqual(bad[0]["peak_v"], peak)
                self.assertEqual((bad[0]["max_v"], bad[0]["t_peak_s"]), (bound, 1e-9))
                for text in (device, f"|{pair}|", f"{peak:g} V", f"> {bound:g} V"):
                    self.assertIn(text, result.message)

    def test_missing_or_invalid_data_fails(self):
        good = wave_text([CLEAN] * 3)
        cases = {
            "no file": None,
            "empty": "",
            "non-finite": wave_text([CLEAN, {**CLEAN, "hg": float("nan")}, CLEAN]),
            "truncated": wave_text([CLEAN] * 2),
            "late start": wave_text([CLEAN] * 2, times=(1e-9, 2e-9)),
            "short row": good + "1 2 3\n",
            "not numbers": good.replace("3.0", "oops", 1),
        }
        for name, wave in cases.items():
            with self.subTest(name):
                result = self.run_point(wave)
                self.assertEqual(result.status, "failed")
                self.assertEqual(result.soa["verdict"], "ERROR")
                self.assertIn("SOA data invalid", result.message)


class ConfigTests(unittest.TestCase):
    def test_refused_at_load_or_plan(self):
        bound = {"max_v": 3.3, "basis": "b"}
        cases = [
            (FRAGMENT, ["tran 1n 2n"], {"sg13_hv_pmos": {"vgs": bound}}),  # no such device
            (FRAGMENT, ["tran 1n 2n"], {"sg13_hv_nmos": {"vxx": bound}}),
            (FRAGMENT, ["tran 1n 2n"], {"sg13_hv_nmos": {"vgs": {**bound, "max_v": 0}}}),
            (FRAGMENT, ["op"], BOUNDS),
            (FRAGMENT, ["tran 1n 2n 1n"], BOUNDS),
            (FRAGMENT + ".subckt a b\n.ends\n", ["tran 1n 2n"], BOUNDS),
            (FRAGMENT + "M1 a b c d model\n", ["tran 1n 2n"], BOUNDS),
            (FRAGMENT + "X9 a b other\n", ["tran 1n 2n"], BOUNDS),
        ]
        for text, analyses, bounds in cases:
            with self.subTest(text=text, analyses=analyses, bounds=bounds):
                with self.assertRaises(soa.SoaError):
                    soa.plan(text, analyses, {"bounds": bounds})

    def test_null_soa_is_not_disabled(self):
        with tempfile.TemporaryDirectory() as tmp, self.assertRaises(ValueError):
            make_tb(Path(tmp), soa=None)

    def test_smoke_testbench_loads(self):
        tb = load(SIM / "smoke")
        self.assertEqual(len(soa.devices_in(tb.captured_netlist().decode())), 4)

    def test_pins_refuse_wrong_revision_and_old_ngspice(self):
        pins = toolchain.load_pins(SIM)
        for revision, ngspice in (("0.2.0", "ngspice-46"), ("unknown", "ngspice-46"),
                                  ("0.3.0", "ngspice-45")):
            with self.subTest(revision=revision, ngspice=ngspice):
                self.assertTrue(toolchain.check(revision, ngspice, "3.12", pins))
        self.assertFalse(toolchain.check("0.3.0", "ngspice-46", "3.12", pins))

    def test_missing_and_unloadable_osdi(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaisesRegex(osdi.OsdiError, "missing.*psp103"):
                osdi.check(fake_pdk(tmp))
            Path(tmp, "psp103.osdi").write_text("junk")
            failed = CompletedProcess([], 1, "", "couldn't be loaded")
            with mock.patch.object(osdi.subprocess, "run", return_value=failed):
                with self.assertRaisesRegex(osdi.OsdiError, "does not load.*psp103"):
                    osdi.check(fake_pdk(tmp))

    def test_project_config_names_both_libraries(self):
        config = pdk_mod._load_config(SIM)
        self.assertEqual([Path(p).name for p in config["model_libs"]],
                         ["cornerMOShv.lib", "cornerMOSlv.lib"])


class CompositionTests(unittest.TestCase):
    def test_45_point_decks(self):
        corners = ["tt", "ff", "ss", "fs", "sf"]
        temps, supplies = [-40.0, 27.0, 125.0], supply_points(3.0, 0.1)
        with tempfile.TemporaryDirectory() as tmp:
            tb = make_tb(Path(tmp))
            seen = set()
            for point in build_grid(resolve_corners(corners), temps, supplies):
                deck = runner.compose_deck(tb, fake_pdk(), point).splitlines()
                libs = [line for line in deck if line.startswith(".lib")]
                section = f"mos_{point.corner.name}"
                self.assertEqual(libs, [f'.lib "/pdk/cornerMOShv.lib" {section}',
                                        f'.lib "/pdk/cornerMOSlv.lib" {section}'])
                self.assertIn(f".temp {point.temp_c!r}", deck)
                self.assertIn(f".param vdd_val={point.vdd!r}", deck)
                self.assertIn("  pre_osdi /pdk/psp103.osdi", deck)
                seen.add((point.corner.name, point.temp_c, point.vdd))
        self.assertEqual(seen, set(itertools.product(corners, temps, supplies)))
        self.assertEqual(len(seen), 45)


if __name__ == "__main__":
    unittest.main()
