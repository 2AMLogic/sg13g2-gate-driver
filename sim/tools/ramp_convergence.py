#!/usr/bin/env python3
"""Solver-convergence cases for the UVLO ramp benches.

``fleet_points.py convergence`` simulates :func:`variants` at :data:`POINTS`.
``--collect DIR`` turns the returned JSON into ``sim/ramp-convergence.csv``, and
the default run renders ``sim/ramp-convergence.md`` from it (``--check`` verifies).
"""

from __future__ import annotations

import argparse
import csv
import dataclasses
import json
import sys
from pathlib import Path

SIM_DIR = Path(__file__).resolve().parents[1]
CSV, REPORT = SIM_DIR / "ramp-convergence.csv", SIM_DIR / "ramp-convergence.md"

_VDDL = ("tt_125c_3.00v", "fs_125c_3.15v", "fs_27c_3.15v", "tt_-40c_2.85v", "ss_-40c_2.85v")
_VDDH = ("sf_-40c_3.00v", "ff_125c_3.00v", "tt_27c_3.15v")
#: The points the 250 ns records scattered at or spiked at, plus a slow/fast corner.
POINTS = {
    "uvl_track": _VDDL, "uvl_07": _VDDL,
    "uvl_track_on": ("fs_27c_3.15v", "tt_-40c_2.85v"), "uvl_07_on": ("fs_27c_3.15v", "tt_-40c_2.85v"),
    "uvh_hi": _VDDH, "uvh_lo": _VDDH,
}
FIELDS = ("bench", "point", "start", "method", "max_step", "status", "v_hr", "v_hf", "v_det_r",
          "v_det_f", "v_ba_det", "peak_v", "peak_device", "peak_pair", "peak_row", "peak_t_s",
          "soa1_v", "soa1_device", "violations")


def variants(tb):
    """``(label, testbench)`` for both integration methods and three maximum steps.
    VDDL benches are also run from the unpreset operating point."""
    low = tb.name.startswith("uvl")
    words = tb.analyses[0].split()
    netlist = tb.captured_netlist().decode()
    free = "\n".join(l for l in netlist.splitlines() if not l.startswith(".ic ")) + "\n"
    for start, text, steps in (("preset" if low else "zero", netlist, ("250n", "25n", "10n") if low
                                else ("250n", "50n", "25n")),
                               *([("free", free, ("250n", "25n"))] if low else [])):
        for method in ("trap", "gear"):
            for step in steps:
                yield f"{start}-{method}-{step}", dataclasses.replace(
                    tb, netlist_bytes=text.encode(), options=(f"method={method}",),
                    analyses=(" ".join([*words[:-1], step]),))


def collect(directory: Path) -> None:
    rows = []
    for path in sorted(directory.glob("*/*/*.json")):
        data = json.loads(path.read_text())
        start, method, step = path.parent.name.split("-")
        stress = data["stress"] or {}
        measured = stress.get("measurements", {})
        row = {"bench": path.parent.parent.name, "point": data["corner_id"], "start": start,
               "method": method, "max_step": step, "status": stress.get("verdict", "ERROR")}
        row.update({k: f"{measured[k]:.6g}" for k in FIELDS if k in measured})
        results = stress.get("results", [])
        if results:
            top = max(results, key=lambda r: r["peak_v"])
            row.update(peak_v=f"{top['signed_v']:.6g}", peak_device=top["device"], peak_pair=top["pair"],
                       peak_row=top["row"], peak_t_s=f"{top['t_peak_s']:.6g}",
                       violations=sum(r["status"] == "FAIL" for r in results))
            gates = [r for r in results if r["pair"] == "vgs"
                     and "_hv_" in r["model"] and r["row"] in ("SOA.1", "SOA.2")]
            top = max(gates, key=lambda r: r["peak_v"])
            row.update(soa1_v=f"{top['signed_v']:.6g}", soa1_device=top["device"])
        rows.append(row)
    with CSV.open("w", newline="") as f:
        writer = csv.DictWriter(f, FIELDS, lineterminator="\n", restval="")
        writer.writeheader()
        writer.writerows(rows)


def render() -> str:
    lines = ["# UVLO ramp solver convergence", "",
             "Generated from [every case](ramp-convergence.csv) by `tools/ramp_convergence.py`. "
             "`start` is the level-shifter state at t = 0: `preset` (the bench's `.ic`), `free` "
             "(no `.ic`, as in the superseded records) or `zero` (VDDH starts at 0 V). "
             "`v_det_r` is the swept rail when `uvok` crosses VDDH/2, `b − a` the shifter "
             "state at that instant. Gate peak is the largest sg13_hv |VGS| in normal polarity.", ""]
    with CSV.open() as f:
        rows = list(csv.DictReader(f))
    for bench in POINTS:
        lines += [f"## `{bench}`", "",
                  "| Point | Start | Method | Max step | Release V | Assert V | Detector rise V | b − a V | "
                  "Largest peak V (device, pair, row) | Gate peak V (device) |", "|" + "---|" * 10]
        for r in rows:
            if r["bench"] == bench:
                lines.append(f"| `{r['point']}` | {r['start']} | {r['method']} | {r['max_step']}s | "
                             f"{r['v_hr'] or '—'} | {r['v_hf'] or '—'} | {r['v_det_r'] or '—'} | "
                             f"{r['v_ba_det'] or '—'} | {r['peak_v'] or 'no complete trace'} "
                             f"({r['peak_device']}, {r['peak_pair']}, {r['peak_row']}) | "
                             f"{r['soa1_v'] or '—'} ({r['soa1_device']}) |")
        lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--collect", type=Path)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.collect:
        collect(args.collect)
    text = render()
    if args.check:
        if not REPORT.is_file() or REPORT.read_text() != text:
            print(f"drifted: {REPORT}", file=sys.stderr)
            return 1
    else:
        REPORT.write_text(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
