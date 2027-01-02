"""Solver cross-checks for switching and absent-rail currents."""

from __future__ import annotations

import argparse
import csv
import dataclasses
import io
import math
import sys
from pathlib import Path

SIM_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SIM_DIR))

from harness import fleet, report, runner, testbench, toolchain  # noqa: E402
from tools import ramp_convergence, summarize  # noqa: E402

CSV = SIM_DIR / "current-convergence.csv"
REPORT = SIM_DIR / "current-convergence.md"
KEY = ("bench", "point", "setting")
SOURCE = ("ngspice", "commit", "deck_sha256", "scoring_sha256")

# Include the previous extrema, both sides of the OUT threshold and the
# earlier timeout. Only the 0 nH benches grade ST.1 and ST.2.
_DIRECT = ("ff_-40c_3.15v", "sf_-40c_3.15v", "ff_125c_3.15v", "ss_-40c_3.15v",
           "ss_125c_2.85v")
_RING = ("fs_125c_3.15v", "ff_-40c_3.15v", "ss_-40c_3.15v", "ff_125c_3.15v",
         "fs_-40c_3.15v", "fs_27c_3.15v", "ff_-40c_3.00v", "ss_125c_3.15v", "sf_27c_3.15v",
         "ss_125c_2.85v")
POINTS = {
    "sw_full_l2": _RING, "sw_lim_l2": _RING,
    "sw_full_l0": _DIRECT, "sw_lim_l0": _DIRECT,
    "seq_vddh_absent_toggle": ("fs_27c_2.85v", "ff_-40c_3.15v", "ff_125c_3.15v"),
    "seq_vddl_absent_hi": ("ff_125c_2.85v", "sf_-40c_2.85v", "ss_27c_3.15v"),
    "seq_vddl_absent_toggle": ("ff_125c_2.85v", "ff_-40c_3.15v", "ss_125c_2.85v",
                               "ff_125c_3.15v", "ss_125c_3.00v"),
}


def variants(tb):
    """Check P45 against a finer step and an independent integration method."""
    ringing = tb.name.endswith("_l2")
    steps = ("1n", "500p", "400p", "250p") if ringing else ("1n", "500p")
    for step in steps:
        for method in ("gear", "trap"):
            options = [f"method={method}", *tb.options[1:]]
            if step == "400p":
                # Additional plain trapezoidal comparison for the points
                # where the tighter charge tolerance collapses the step.
                if method != "trap":
                    continue
                options = ["method=trap", "reltol=1e-4", "chgtol=1e-13"]
            elif step == "250p":
                options = [f"method={method}", "reltol=7.5e-5", "chgtol=1e-13"]
            elif step == "500p":
                if ringing:
                    options[1] = "reltol=5e-5"
                else:
                    options.append("trtol=3")
            if method == "trap" and not ringing:
                # Suppress the alternating trapezoidal mode in quiet current
                # windows. Ringing voltage is checked with undamped trap.
                options.append("xmu=0.49")
            tran = tb.analyses[0].rsplit(" ", 1)[0] + " " + step
            yield f"{method}-{step}", dataclasses.replace(
                tb, options=tuple(options), analyses=(tran, *tb.analyses[1:]))


def metrics(tb):
    if tb.name.endswith("_l2"):
        return ("out_max", "out_min", "dt_r", "dt_f", "t_pd_r")
    return tuple(k for k in tb.measure if k.startswith(("dt_", "q_st_", "i_st_", "signed_"))
                 or (tb.name.startswith("seq_") and k.startswith("i_") and k in tb.checks))


def cases():
    grid = {p.corner_id: p for p in summarize.GRID}
    for bench, ids in POINTS.items():
        tb = testbench.load(SIM_DIR / bench)
        record = max((SIM_DIR / bench / "records").glob("*.md"))
        points = summarize.load_points(SIM_DIR / bench / "corners" / record.stem)
        for cid in ids:
            for setting, variant in variants(tb):
                yield (bench, cid, setting), variant, grid[cid], points[cid]


def collect(directory):
    """Use the actual recorded P45 run as the baseline, never a separate replay."""
    models = ramp_convergence.pinned_deck_pdk()
    rows = []
    files = set(directory.rglob("*.json"))
    for key, tb, pt, baseline in cases():
        bench, cid, setting = key
        row = dict(zip(KEY, key))
        if setting == "gear-1n":
            row.update(baseline["scoring"])
            values = baseline["measurements"]
        else:
            folder = directory / bench / setting
            result, = fleet.load_results(tb, models, [pt], folder)
            files.remove(folder / f"{cid}.json")
            row.update(result.scoring)
            values = result.measurements
            if result.status != "ok":
                if "Timestep too small" not in result.message or not bench.endswith("_l2"):
                    raise ValueError(f"{key}: incomplete simulation {result.message}")
                # Preserve the abort as a diagnostic. Never use its partial peak.
                row["status"] = "step failure"
                rows.append(row)
                continue
        row.update(status="ok", **{k: values[k] for k in metrics(tb)})
        rows.append(row)
    if files:
        raise ValueError(f"unexpected case {next(iter(files))}")
    columns = sorted(set().union(*rows) - set(KEY + SOURCE + ("status",)))
    data = io.StringIO()
    writer = csv.DictWriter(data, (*KEY, "status", *columns, *SOURCE), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return data.getvalue()


def validate(rows):
    """Require both methods, refinement and consistent grades at every point."""
    expected = {key: (tb, pt, base) for key, tb, pt, base in cases()}
    models = ramp_convergence.pinned_deck_pdk()
    groups = {}
    versions = set()
    for row in rows:
        key = tuple(row[k] for k in KEY)
        if key not in expected:
            raise ValueError(f"unexpected or duplicate case {key}")
        tb, pt, base = expected.pop(key)
        fleet.validate_source(tb, models, pt, row, key)
        versions.add(row["ngspice"])
        group = groups.setdefault(key[:2], {})
        setting = key[-1]
        if row["status"] == "step failure" and key[0].endswith("_l2") and setting != "gear-1n":
            if any(row[k] for k in metrics(tb)):
                raise ValueError(f"aborted measurement {key}")
            continue
        values = {k: float(row[k]) for k in metrics(tb)}
        if row["status"] != "ok" or not all(map(math.isfinite, values.values())):
            raise ValueError(f"incomplete measurement {key}")
        if setting == "gear-1n":
            if (base["status"] != "ok" or any(base["measurements"][k] != v for k, v in values.items())
                    or any(row[k] != base["scoring"][k] for k in SOURCE)):
                raise ValueError(f"P45 baseline mismatch {key}")
        group[setting] = values
    if expected:
        raise ValueError(f"missing {len(expected)} cases, first {next(iter(expected))}")
    if len(versions) != 1 or toolchain.check(models.version, versions.pop(), sys.version.split()[0]):
        raise ValueError("mixed or unpinned simulator versions")
    grid = {p.corner_id: p for p in summarize.GRID}
    for (bench, cid), group in groups.items():
        if len(group) < 3 or not any(k.startswith("trap-") for k in group):
            raise ValueError(f"insufficient method or step coverage at {bench} {cid}")
        tb = testbench.load(SIM_DIR / bench)
        checks = {k: tb.checks[k] for k in metrics(tb) if k in tb.checks}
        grades = set()
        for values in group.values():
            point = runner.PointResult(grid[cid], "ok", values)
            failures = report.evaluate_checks(checks, [point], {})
            grades.add(tuple((f["measurement"], f["kind"]) for f in failures))
        if len(grades) != 1:
            raise ValueError(f"unresolved grades at {bench} {cid}")
    return groups


def render(data):
    rows = list(csv.DictReader(io.StringIO(data)))
    groups = validate(rows)
    completed = sum(map(len, groups.values()))
    lines = ["# Switching and absent-rail convergence", "",
             f"At all {len(groups)} selected points the completed runs agree on the compared grades. "
             f"Of {len(rows)} [solver cases](current-convergence.csv), {completed} completed. "
             "A step failure means ngspice stopped early. Those cases contribute no values. "
             "Each range includes P45, both methods and at least one finer run.", "",
             "P45 uses Gear with a 1 ns step ceiling and reltol 1e-4. For 0 nH and absent rails, "
             "both methods use chgtol 1e-18 and repeat at 500 ps with trtol 3. "
             "Trapezoidal integration uses xmu 0.49 to damp the alternating current error. "
             "The 2 nH comparisons use plain trapezoidal and Gear integration. "
             "The 1 ns and 500 ps runs use chgtol 1e-14, with reltol 5e-5 at 500 ps. "
             "At chgtol 1e-13 the extra trapezoidal run uses 400 ps and reltol 1e-4. "
             "Both methods also run at 250 ps and reltol 7.5e-5.", "",
             "The CSV gives SI values and signed extrema. Quiet current is the largest absolute "
             "sample 100–400 ns after either crossing. ST uses the full half-cycle. "
             "The absent-rail means average magnitudes in the original measurement windows.", ""]
    for suffix, title, columns in (
        ("_l0", "0 nH", ("Rising DT (ps)", "Falling DT (ps)", "Larger charge (pC)",
                         "Larger peak (mA)", "Quiet current (nA)")),
        ("_l2", "2 nH", ("OUT minimum (V)", "OUT maximum (V)", "≤ 3.30 V")),
        ("", "Absent rails", ("Largest graded peak (µA)", "Larger IN mean (nA)", "Absent mean (nA)")),
    ):
        lines.extend([f"## {title}", "", "| Bench | Point | Complete | " + " | ".join(columns) + " |",
                      "|" + "---|" * (3 + len(columns))])
        for (bench, cid), group in groups.items():
            if not (bench.endswith(suffix) if suffix else bench.startswith("seq_")):
                continue

            def span(scale, *keys):
                v = [max(m[k] for k in keys) * scale for m in group.values()]
                return f"{min(v):.7g} to {max(v):.7g}"

            if suffix == "_l0":
                quiet = max(abs(v) for m in group.values() for k, v in m.items() if k.startswith("signed_"))
                items = (span(1e12, "dt_r"), span(1e12, "dt_f"), span(1e12, "q_st_r", "q_st_f"),
                         span(1e3, "i_st_r", "i_st_f"), f"{quiet * 1e9:.4g}")
            elif suffix == "_l2":
                items = (span(1, "out_min"), span(1, "out_max"),
                         "pass" if group["gear-1n"]["out_max"] <= 3.30 else "fail")
            else:
                rail = "i_h" if "vddh" in bench else "i_l"
                items = (span(1e6, "i_in_pk", rail + "_pk"), span(1e9, "i_in_dc_on", "i_in_dc_off"),
                         span(1e9, rail + "_dc_on"))
            total = 7 if suffix == "_l2" else 4
            lines.append(f"| `{bench}` | `{cid}` | {len(group)}/{total} | " + " | ".join(items) + " |")
        lines.append("")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--collect", type=Path)
    mode.add_argument("--check", action="store_true")
    args = parser.parse_args()
    try:
        data = collect(args.collect) if args.collect else CSV.read_text()
        text = render(data)
        if args.check:
            if REPORT.read_text() != text:
                raise ValueError(f"drifted: {REPORT}")
        else:
            if args.collect:
                CSV.write_text(data)
            REPORT.write_text(text)
    except (OSError, ValueError, KeyError, TypeError, fleet.FleetError) as exc:
        sys.exit(f"cannot rebuild solver comparison: {exc}")


if __name__ == "__main__":
    main()
