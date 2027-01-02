#!/usr/bin/env python3
"""Simulate and score bench points on a fleet instance, returning only JSON.

Submitted by ``repo-script-submit.py`` (see sim/README.md), one shard per bench
or per convergence set. Not for running a grid on a shared worker.

  fleet_points.py grid <bench>...            the bench's P45 grid as committed
  fleet_points.py chain <step_/pwr_ bench>...
      the four threshold ramps, then these grids rendered from their thresholds
  fleet_points.py convergence <bench>...     sim/tools/ramp_convergence.py's cases
  fleet_points.py current <bench>...         switching and backfeed refinements
  fleet_points.py sequence <bench>...        power-sequence, step and hold refinements
"""

from __future__ import annotations

import argparse
import dataclasses
import os
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

SIM_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SIM_DIR))

from harness import corners, fleet, osdi, pdk as pdk_mod, runner, testbench, toolchain  # noqa: E402
from tools import build_benches, current_convergence, ramp_convergence, sequence_convergence  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("grid", "chain", "convergence", "current", "sequence"))
    parser.add_argument("benches", nargs="+")
    parser.add_argument("--out", type=Path, default=SIM_DIR / "_fleet")
    parser.add_argument("--corners", default="mos", help="comma-separated, grid mode only")
    parser.add_argument("--jobs", type=int, default=os.cpu_count())
    parser.add_argument("--timeout", type=int, default=2400)
    args = parser.parse_args()
    os.environ.setdefault("PDK", os.environ.get("PDK_VARIANT", "ihp-sg13g2"))
    pdk = pdk_mod.find_pdk(SIM_DIR)
    ngspice = runner.ngspice_version()
    drifts = toolchain.check(pdk.version, ngspice, sys.version.split()[0])
    if drifts:
        print(toolchain.format_drifts(drifts), file=sys.stderr)
        return 3
    osdi.check(pdk)
    try:
        commit = fleet.source_commit()
    except fleet.FleetError as exc:
        parser.error(str(exc))

    def planned(benches):
        tasks = []
        for bench in benches:
            tb = testbench.load(str(SIM_DIR / bench))
            points = corners.build_grid(corners.resolve_corners(args.corners.split(",")), tb.temperatures_c,
                                        corners.supply_points(tb.nominal_supply_v, tb.supply_tolerance))
            if args.mode in ("grid", "chain"):
                tasks += [(tb, point, args.out / bench) for point in points]
            else:
                plan = {"convergence": ramp_convergence, "current": current_convergence,
                        "sequence": sequence_convergence}[args.mode]
                tasks += [(variant, point, args.out / args.mode / bench / label)
                          for point in points if point.corner_id in plan.POINTS[bench]
                          for label, variant in plan.variants(tb)
                          if args.mode == "convergence" or label != plan.baseline_setting(tb)]
        return tasks

    def render_from(ramps):
        """Write the benches that need thresholds from the ramps just run."""
        measured = {}
        for key, slug in build_benches.MATCHING_RAMP.items():
            tb = testbench.load(str(SIM_DIR / slug))
            points = [point for ramp, point, _ in ramps if ramp.name == slug]
            measured[key] = {r.point.corner_id: build_benches.threshold_pair(r.measurements)
                             for r in fleet.load_results(tb, pdk, points, args.out / slug)}
        for bench in build_benches.benches(measured):
            if bench["slug"] in args.benches:
                folder = SIM_DIR / bench["slug"] / "testbench"
                folder.mkdir(parents=True, exist_ok=True)
                (folder / f"{bench['slug']}.spice").write_text(bench["spice"])
                (folder / "tb.json").write_text(build_benches.render(bench["tb"]))

    def one(task):
        tb, point, out = task
        with tempfile.TemporaryDirectory(prefix=f"{tb.name}-") as tmp:
            work = Path(tmp)
            tb = dataclasses.replace(tb)  # freeze() binds a testbench to one directory
            testbench.freeze(tb, work / "frozen")
            result = runner.run_point(tb, pdk, point, work, args.timeout, num_threads=1)
            fleet.save(out, tb, pdk, result, ngspice, commit)
        print(out.relative_to(args.out), point.corner_id, result.status, f"{result.seconds:.0f}s", flush=True)

    with ThreadPoolExecutor(args.jobs) as pool:
        if args.mode == "chain":
            ramps = planned(build_benches.MATCHING_RAMP.values())
            list(pool.map(one, ramps))
            render_from(ramps)
        list(pool.map(one, planned(args.benches)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
