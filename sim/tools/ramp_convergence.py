#!/usr/bin/env python3
"""Collect and check the complete UVLO ramp solver comparison without a local PDK."""

from __future__ import annotations

import argparse
import csv
import dataclasses
import json
import math
import sys
from pathlib import Path

SIM_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SIM_DIR))

from harness import corners, fleet, pdk, testbench, toolchain  # noqa: E402

CSV, REPORT = SIM_DIR / "ramp-convergence.csv", SIM_DIR / "ramp-convergence.md"

# Original scatter/spike cases, plus the P45 peak and forward-bias extremes.
_VDDL = ("tt_125c_3.00v", "fs_125c_3.15v", "fs_27c_3.15v", "tt_-40c_2.85v",
         "ss_-40c_2.85v", "ss_-40c_3.15v")
_VDDH = ("sf_-40c_3.00v", "ff_125c_3.00v", "tt_27c_3.15v", "sf_-40c_3.15v",
         "ss_-40c_2.85v", "ss_-40c_3.00v", "ss_-40c_3.15v")
POINTS = {
    "uvl_track": _VDDL, "uvl_07": _VDDL,
    "uvl_track_on": _VDDL, "uvl_07_on": _VDDL,
    "uvh_hi": _VDDH, "uvh_lo": _VDDH,
}
# Tighten both the quiet-interval ceiling and the local truncation error control.
STEPS = {"2u": "0.1", "1u": "0.05", "500n": "0.025"}
KEY = ("bench", "point", "start", "method", "max_step")
THRESHOLDS = ("v_hr", "v_hf", "v_det_r", "v_det_f")
MEASUREMENTS = (*THRESHOLDS, "v_ba_det", "t_event_step")
PEAKS = ("peak_v", "gate_v", "xuh1n_vds", "xpg3m_vgd", "forward_v")
FIELDS = (*KEY, "status", *MEASUREMENTS, *PEAKS, "peak_device", "peak_pair", "peak_row",
          "peak_t_s", "gate_device", "forward_device", "violations", "ngspice", "commit", "deck_sha256", "scoring_sha256")


def variants(tb):
    """Use the bench's preset or a zero VDDH start, and diagnose the unpreset latch."""
    low = tb.name.startswith("uvl")
    words = tb.analyses[0].split()
    netlist = tb.captured_netlist().decode()
    starts = [("preset" if low else "zero", netlist, tuple(STEPS))]
    # The two preset benches become the same circuit without the preset sources.
    if low and not tb.name.endswith("_on"):
        free = "\n".join(line for line in netlist.splitlines() if not line.startswith(("BPRU ", "BPRD "))) + "\n"
        starts.append(("free", free, ("2u", "1u")))
    for start, text, steps in starts:
        for method in ("trap", "gear"):
            for step in steps:
                options = (f"method={method}", f"trtol={STEPS[step]}", *tb.options[2:])
                # Slightly damped trapezoidal integration for the unforced start
                # only. All comparisons with defined starts use plain trap.
                if start == "free" and method == "trap":
                    options += ("xmu=0.49",)
                yield f"{start}-{method}-{step}", dataclasses.replace(
                    tb, netlist_bytes=text.encode(), options=options,
                    analyses=(" ".join([*words[:-1], step]),))


def pinned_deck_pdk():
    """Only for hashing portable decks in CI. No model files are opened."""
    config = json.loads((SIM_DIR / "pdk.json").read_text())

    class PinnedDeck(pdk.Pdk):
        version = toolchain.load_pins(SIM_DIR)["pdk_version"]

    return PinnedDeck(name=config["name"], variant=config["default_variant"], source="pins",
                      path=SIM_DIR / "_pdk", model_libs_rel=tuple(config["model_libs"]),
                      osdi_rel=tuple(config["osdi"]), design_include_rel=config.get("design_include"))


#: ngspice could not advance. Allowed only for the trapezoidal VDDH cross-checks.
STOPPED = "step failure"
fleet_source = ("ngspice", "commit", "deck_sha256", "scoring_sha256")


def may_stop(key):
    bench, _, _, method, _ = key
    return bench.startswith("uvh") and method == "trap"


def cases():
    """Index by the full identity, independent of what a partial collection returned."""
    expected = {}
    for bench, ids in POINTS.items():
        tb = testbench.load(SIM_DIR / bench)
        grid = corners.build_grid(corners.resolve_corners(tb.corners), tb.temperatures_c,
                                  corners.supply_points(tb.nominal_supply_v, tb.supply_tolerance))
        points = {pt.corner_id: pt for pt in grid}
        for label, variant in variants(tb):
            for cid in ids:
                expected[(bench, cid, *label.split("-"))] = variant, points[cid]
    return expected


def validate(rows):
    """Reject partial or stale CSV evidence even when its Markdown matches."""
    pending = cases()
    models = pinned_deck_pdk()
    versions = set()
    for row in rows:
        key = tuple(row[k] for k in KEY)
        if key not in pending:
            raise ValueError(f"duplicate or unexpected case {key}")
        tb, point = pending.pop(key)
        fleet.validate_source(tb, models, point, row, key)
        versions.add(row["ngspice"])
        if row["status"] == STOPPED and may_stop(key):
            if any(row[k] for k in FIELDS if k not in (*KEY, "status", *fleet_source)):
                raise ValueError(f"stopped run with readings {key}")
            continue
        if set(row) != set(FIELDS) or not all(row.values()):
            raise ValueError(f"incomplete row {key}")
        if not all(math.isfinite(float(row[k])) for k in (*MEASUREMENTS, *PEAKS, "peak_t_s")):
            raise ValueError(f"nonfinite result {key}")
        count = int(row["violations"])
        if count < 0 or row["status"] != ("FAIL" if count else "PASS"):
            raise ValueError(f"inconsistent stress verdict {key}")
        if not 0 < float(row["t_event_step"]) <= 1e-9:
            raise ValueError(f"unresolved threshold crossing {key}")
    if pending:
        raise ValueError(f"missing {len(pending)} cases, first {next(iter(pending))}")
    if len(versions) != 1 or toolchain.check(models.version, versions.pop(), sys.version.split()[0]):
        raise ValueError("mixed or unpinned simulator versions")


def collect(directory: Path) -> None:
    models = pinned_deck_pdk()
    rows = []
    files = set(directory.rglob("*.json"))
    for key, (tb, point) in cases().items():
        bench, cid, *label = key
        folder = directory / bench / "-".join(label)
        result, = fleet.load_results(tb, models, [point], folder)
        files.remove(folder / f"{cid}.json")
        stress = result.soa
        if result.status != "ok" and may_stop(key) and "Timestep too small" in result.message:
            # Keep the early stop in the table without any partial reading.
            rows.append({**dict.fromkeys(FIELDS, ""), **dict(zip(KEY, key)), **result.scoring, "status": STOPPED})
            continue
        if result.status != "ok" or not stress or stress["verdict"] not in ("PASS", "FAIL"):
            raise ValueError(f"{key}: incomplete simulation {result.message}")
        results = stress["results"]
        top = max(results, key=lambda r: r["peak_v"])
        gate = max((r for r in results if r["pair"] == "vgs" and "_hv_" in r["model"]
                    and r["row"] in ("SOA.1", "SOA.2")), key=lambda r: r["peak_v"])
        forward = max((r for r in results if r["row"] == "SOA.7"), key=lambda r: r["peak_v"])
        row = dict(zip(KEY, key))
        row.update(result.scoring)
        row.update({k: f"{result.measurements[k]:.10g}" for k in MEASUREMENTS})
        row.update(status=stress["verdict"], peak_v=f"{top['signed_v']:.10g}", peak_device=top["device"],
                   peak_pair=top["pair"], peak_row=top["row"], peak_t_s=f"{top['t_peak_s']:.10g}",
                   violations=str(sum(r["status"] == "FAIL" for r in results)),
                   gate_v=f"{gate['signed_v']:.10g}", gate_device=gate["device"],
                   forward_v=f"{forward['signed_v']:.10g}", forward_device=forward["device"])
        for name in ("xuh1n_vds", "xpg3m_vgd"):
            device, pair = name.split("_")
            peak = max((r for r in results if r["device"] == device and r["pair"] == pair),
                       key=lambda r: r["peak_v"])
            row[name] = f"{peak['signed_v']:.10g}"
        rows.append(row)
    if files:
        raise ValueError(f"unexpected result {next(iter(files))}")
    validate(rows)
    with CSV.open("w", newline="") as f:
        writer = csv.DictWriter(f, FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def limits(group, name):
    values = [abs(float(r[name])) for r in group]
    return min(values), max(values)


def render() -> str:
    with CSV.open() as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != list(FIELDS):
            raise ValueError("unexpected convergence CSV columns")
        rows = list(reader)
    validate(rows)
    groups = {(bench, cid): [] for bench, ids in POINTS.items() for cid in ids}
    for row in rows:
        if row["start"] != "free" and row["status"] != STOPPED:
            groups[row["bench"], row["point"]].append(row)
    stopped = sum(r["status"] == STOPPED for r in rows)
    single = sum(all(r["method"] == "gear" for r in group) for group in groups.values())
    agree = sum(len({r["status"] for r in group}) == 1 for group in groups.values())
    peak_ranges = [limits(group, "peak_v") for group in groups.values()]
    spread = max(hi - lo for lo, hi in peak_ranges)
    lines = ["# UVLO ramp solver convergence", "",
             f"All completed runs give the same stress verdict at {agree}/{len(groups)} points with "
             f"defined starting states. The largest spread in peak magnitude is {spread * 1e6:.3g} µV.", "",
             f"{stopped} of the trapezoidal VDDH ramps stopped with \"Timestep too small\" and give no "
             f"reading. Every Gear run completed. At {single} points no trapezoidal run completed, so "
             "only the three Gear settings support the result there.", "",
             f"All {len(rows)} [cases](ramp-convergence.csv) use the pinned models. "
             "The full ramps use isolated voltage followers driving 10 pF capacitors to control "
             "local step size. The 2, 1 and 0.5 µs ceilings use trtol 0.1, 0.05 and 0.025 respectively. "
             "P45 uses the 2 µs setting with Gear. Event step is the largest actual sample "
             "interval across the two detector trips, OUT release, completion, assertion and return low.", "",
             "The table compares both methods and all three settings at each defined starting state. "
             "Threshold spread is the largest range of any one of the four rail thresholds. "
             "Peak ranges use absolute voltages. Gate peak covers normal-polarity HV VGS. "
             "Free starts omit the forced latch state and are diagnostic only. They use the 2 and 1 µs "
             "settings, with xmu 0.49 for trap. "
             "The CSV retains those runs, signed values, peak locations, shifter state and source hashes.", "",
             "| Bench | Point | Max event step (ps) | Threshold spread (µV) | Largest peak (V) | "
             "Gate peak (V) | xuh1n VDS (V) | xpg3m VGD (V) | SOA.7 peak (V) | Stress passes | Trap runs |",
             "|" + "---|" * 11]
    for (bench, cid), group in groups.items():
        ranges = {k: limits(group, k) for k in (*THRESHOLDS, *PEAKS)}
        width = max(ranges[k][1] - ranges[k][0] for k in THRESHOLDS)
        peaks = " | ".join(f"{ranges[k][0]:.6f}–{ranges[k][1]:.6f}" for k in PEAKS)
        passed = sum(r["status"] == "PASS" for r in group)
        trap = sum(r["method"] == "trap" for r in group)
        lines.append(f"| `{bench}` | `{cid}` | {limits(group, 't_event_step')[1] * 1e12:.3f} | "
                     f"{width * 1e6:.4g} | {peaks} | {passed}/{len(group)} | {trap}/3 |")
    return "\n".join(lines) + "\n"


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--collect", type=Path)
    mode.add_argument("--check", action="store_true")
    args = parser.parse_args(argv)
    try:
        if args.collect:
            collect(args.collect)
        text = render()
        if args.check:
            if not REPORT.is_file() or REPORT.read_text() != text:
                raise ValueError(f"drifted: {REPORT}")
        else:
            REPORT.write_text(text)
    except (OSError, ValueError, KeyError, TypeError, fleet.FleetError) as exc:
        print(f"cannot rebuild convergence evidence: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
