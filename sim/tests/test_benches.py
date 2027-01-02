"""The committed benches are the ones build_benches.py renders from the schematic netlist."""

import sys
import unittest
from pathlib import Path

SIM_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SIM_DIR / "tools"))
sys.path.insert(0, str(SIM_DIR))

import build_benches  # noqa: E402


class BenchesTest(unittest.TestCase):
    def test_committed_benches_match_generator(self):
        self.assertEqual(build_benches.main(["--check"]), 0)

    def test_every_bench_embeds_the_schematic_netlist(self):
        dut = build_benches.dut_lines()
        self.assertGreater(len(dut), 60)
        for bench in build_benches.benches():
            text = (SIM_DIR / bench["slug"] / "testbench" / f"{bench['slug']}.spice").read_text()
            for line in dut:
                self.assertIn(line, text, f"{bench['slug']} lacks {line}")
            self.assertEqual(text, bench["spice"])

    def test_p45_pairing_is_exact(self):
        for vddh, vddl in ((2.85, 1.08), (3.0, 1.2), (3.15, 1.32)):
            self.assertAlmostEqual(eval(build_benches.VDDL_OF_VDDH, {"vdd_val": vddh}), vddl, places=9)

    def test_ports_and_no_forbidden_directives(self):
        netlist = build_benches.DUT_NETLIST.read_text()
        for port in ("vddh", "vddl", "vss", "in", "out"):
            self.assertIn(f"*.iopin {port}\n", netlist)
        self.assertNotIn("xxx", netlist)


if __name__ == "__main__":
    unittest.main()
