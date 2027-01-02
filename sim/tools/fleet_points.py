#!/usr/bin/env python3
"""Simulate and score bench points on a fleet instance, returning only JSON.

Submitted by ``repo-script-submit.py`` (see sim/README.md), one shard per bench
or per convergence set. Not for running a grid on a shared worker.

  fleet_points.py grid <bench>...            the bench's P45 grid as committed
  fleet_points.py convergence <bench>...     sim/tools/ramp_convergence.py's cases
  fleet_points.py current <bench>...         switching and backfeed refinements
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
from tools import current_convergence, ramp_convergence  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("grid", "convergence", "current"))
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
    tasks = []
    for bench in args.benches:
        tb = testbench.load(str(SIM_DIR / bench))
        points = corners.build_grid(corners.resolve_corners(args.corners.split(",")), tb.temperatures_c,
                                    corners.supply_points(tb.nominal_supply_v, tb.supply_tolerance))
        if args.mode == "grid":
            tasks += [(tb, point, args.out / bench) for point in points]
        else:
            plan = ramp_convergence if args.mode == "convergence" else current_convergence
            tasks += [(variant, point, args.out / args.mode / bench / label)
                      for point in points if point.corner_id in plan.POINTS[bench]
                      for label, variant in plan.variants(tb)
                      if args.mode != "current" or label != current_convergence.baseline_setting(tb)]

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
        list(pool.map(one, tasks))
    return 0


if __name__ == "__main__":
    sys.exit(main())
