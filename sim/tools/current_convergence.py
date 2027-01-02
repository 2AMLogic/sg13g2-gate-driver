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

from harness import fleet, report, runner, soa, testbench, toolchain  # noqa: E402
from tools import ramp_convergence, summarize  # noqa: E402

CSV = SIM_DIR / "current-convergence.csv"
REPORT = SIM_DIR / "current-convergence.md"
KEY = ("bench", "point", "setting")
SOURCE = ("ngspice", "commit", "deck_sha256", "scoring_sha256")

# Every 27 C corner at the highest supply, where SOA.1 is ratified, the extrema
# of OUT, delay and dead-time, and both sides of the 3.30 V limits. Only the
# 0 nH benches grade ST.1 and ST.2.
_DIRECT = ("ff_-40c_3.15v", "sf_-40c_3.15v", "ff_27c_3.15v", "sf_27c_3.15v",
           "ff_125c_3.15v", "sf_125c_3.15v", "ss_-40c_2.85v", "ss_125c_2.85v")
_RING = ("tt_27c_3.15v", "ff_27c_3.15v", "ss_27c_3.15v", "fs_27c_3.15v", "sf_27c_3.15v",
         "ff_-40c_3.15v", "ff_-40c_3.00v", "ff_-40c_2.85v", "sf_-40c_3.15v", "sf_-40c_2.85v",
         "fs_-40c_3.15v", "ss_-40c_2.85v", "ff_125c_3.15v", "ss_125c_2.85v")
POINTS = {
    "sw_full_l2": _RING, "sw_lim_l2": _RING,
    # The one DT.1 miss, and the lead setup with the largest final-gate VDS.
    "sw_full_l1": ("ff_-40c_3.15v", "ff_27c_3.15v", "ff_125c_3.15v"),
    "sw_full_lh2": ("ff_-40c_3.15v", "ff_27c_3.15v", "ff_125c_3.15v"),
    "sw_full_l0": _DIRECT, "sw_lim_l0": _DIRECT,
    "seq_vddh_absent_toggle": ("fs_27c_2.85v", "ff_-40c_3.15v", "ff_125c_3.15v"),
    "seq_vddl_absent_hi": ("ff_125c_2.85v", "sf_-40c_2.85v", "ss_27c_3.15v"),
    "seq_vddl_absent_toggle": ("ff_125c_2.85v", "ff_-40c_3.15v", "ss_125c_2.85v",
                               "ff_125c_3.15v", "ss_125c_3.00v"),
}


def baseline_setting(tb):
    """Label the actual recorded deck, including tran's final tmax argument."""
    method = tb.options[0].removeprefix("method=")
    return f"{method}-{tb.analyses[0].split()[-1]}"


def ringing(bench):
    return bench.startswith("sw_") and not bench.endswith("_l0")


def variants(tb):
    """Compare P45 with a second integrator and a finer step."""
    yield baseline_setting(tb), tb
    if tb.name.startswith("seq_"):
        settings = (("trap", "1n"), ("gear", "500p"), ("trap", "500p"))
    elif ringing(tb.name):
        settings = (("trap", "100p"), ("gear", "75p"))
        # Extra full-swing refinement includes the reviewed marginal peaks.
        if tb.name == "sw_full_l2":
            settings += (("trap", "75p"),)
    else:
        settings = (("gear", "75p"), ("trap", "75p"), ("trap", "100p"))
    for method, step in settings:
        options = [f"method={method}", *tb.options[1:]]
        if ringing(tb.name) and step == "75p":
            options[1] = "reltol=5e-5"
        elif step in ("75p", "500p"):
            options.append("trtol=3")
        if method == "trap" and not ringing(tb.name):
            # Damp the alternating trapezoidal mode in quiet current windows.
            options.append("xmu=0.49")
        tran = tb.analyses[0].rsplit(" ", 1)[0] + " " + step
        yield f"{method}-{step}", dataclasses.replace(
            tb, options=tuple(options), analyses=(tran, *tb.analyses[1:]))


# Largest HV magnitude over all devices, in the two pairs with the least margin.
# The gate peak uses the normal drive polarity that SOA.1 and SOA.2 bound.
PEAKS = {("vgs", "SOA.1"): "hv_gate_v", ("vgs", "SOA.2"): "hv_gate_v",
         ("vds", "SOA.4"): "hv_vds_v", ("vds", "SOA.5"): "hv_vds_v"}


def add_peak(values, row):
    name = PEAKS.get((row["pair"], row["row"]))
    if name and "_hv_" in row["model"]:
        values[name] = max(values.get(name, 0.0), abs(float(row["signed_v"])))


def metrics(tb):
    if ringing(tb.name):
        return ("out_max", "out_min", "dt_r", "dt_f", "t_pd_r", "t_pd_f", "hv_gate_v", "hv_vds_v")
    names = tuple(k for k in tb.measure if k.startswith(("dt_", "q_st_", "i_st_", "signed_"))
                  or (tb.name.startswith("seq_") and k.startswith("i_") and k in tb.checks))
    return names + (("hv_gate_v", "hv_vds_v") if tb.name.startswith("sw_") else ())


def cases():
    grid = {p.corner_id: p for p in summarize.GRID}
    for bench, ids in POINTS.items():
        tb = testbench.load(SIM_DIR / bench)
        record = max((SIM_DIR / bench / "records").glob("*.md"))
        bundle = SIM_DIR / bench / "corners" / record.stem
        points = summarize.load_points(bundle)
        if bench.startswith("sw_"):
            with (bundle / "stress.csv").open() as f:
                for row in csv.DictReader(f):
                    add_peak(points[row["corner_id"]]["measurements"], row)
        for cid in ids:
            for setting, variant in variants(tb):
                base = points[cid] if setting == baseline_setting(tb) else None
                yield (bench, cid, setting), variant, grid[cid], base


def collect(directory):
    """Use the actual recorded P45 run as the baseline, never a separate replay."""
    models = ramp_convergence.pinned_deck_pdk()
    rows = []
    files = set(directory.rglob("*.json"))
    for key, tb, pt, baseline in cases():
        bench, cid, setting = key
        row = dict(zip(KEY, key))
        if baseline is not None:
            if baseline["status"] != "ok" or not baseline.get("scoring"):
                raise ValueError(f"{key}: incomplete or unscored P45 baseline")
            fleet.validate_source(tb, models, pt, baseline["scoring"], key)
            row.update(baseline["scoring"])
            values = baseline["measurements"]
        else:
            folder = directory / bench / setting
            result, = fleet.load_results(tb, models, [pt], folder)
            files.remove(folder / f"{cid}.json")
            row.update(result.scoring)
            values = result.measurements
            if result.status != "ok":
                # Retain early stops without using any partial measurements.
                if bench.startswith("sw_") and "Timestep too small" in result.message:
                    row["status"] = "step failure"
                elif bench.startswith("sw_") and "ngspice exit -15" in result.message:
                    row["status"] = "terminated"
                else:
                    raise ValueError(f"{key}: incomplete simulation {result.message}")
                rows.append(row)
                continue
            if bench.startswith("sw_"):
                for peak in result.soa["results"]:
                    add_peak(values, peak)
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
        if row["status"] in ("step failure", "terminated") and key[0].startswith("sw_") and base is None:
            if any(row[k] for k in metrics(tb)):
                raise ValueError(f"aborted measurement {key}")
            continue
        values = {k: float(row[k]) for k in metrics(tb)}
        if row["status"] != "ok" or not all(map(math.isfinite, values.values())):
            raise ValueError(f"incomplete measurement {key}")
        if base is not None:
            if (base["status"] != "ok" or not base.get("scoring")
                    or any(base["measurements"][k] != v for k, v in values.items())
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
    totals = {bench: len(list(variants(testbench.load(SIM_DIR / bench)))) for bench in POINTS}
    lines = ["# Switching and absent-rail convergence", "",
             f"At all {len(groups)} selected points the completed runs agree on the compared "
             "functional grades. The largest HV terminal voltages are shown separately below. "
             f"Of {len(rows)} [solver cases](current-convergence.csv), {completed} completed. "
             "A step failure means ngspice could not advance. Terminated runs stopped externally. "
             "Neither contributes partial readings. "
             "Each range includes P45, both methods and at least one finer run.", "",
             "P45 uses Gear with reltol 1e-4 and a maximum step of 100 ps for switching "
             "and 1 ns for absent rails. The 0 nH runs repeat with both methods at 75 ps and trtol 3, "
             "and with trapezoidal integration at 100 ps. The inductive comparisons use chgtol 1e-14, "
             "undamped trapezoidal integration at 100 ps and Gear at 75 ps with reltol 5e-5. "
             "`sw_full_l2` also includes trapezoidal runs at 75 ps with reltol 5e-5. "
             "The absent-rail runs use both methods at 1 ns and 500 ps, with trtol 3 at 500 ps. "
             "The 0 nH and absent-rail benches use chgtol 1e-18 and damp the trapezoidal "
             "current error with xmu 0.49.", "",
             "The CSV gives SI values and signed extrema. Quiet current is the largest absolute "
             "sample 100–400 ns after either crossing. ST uses the full half-cycle. "
             "The absent-rail means average magnitudes in the original measurement windows.", ""]
    for suffix, title, columns in (
        ("_l0", "0 nH", ("Rising DT (ps)", "Falling DT (ps)", "Larger charge (pC)",
                         "Larger peak (mA)", "Quiet current (nA)")),
        ("_l2", "Inductive leads", ("Falling DT (ps)", "OUT minimum (V)", "OUT maximum (V)")),
        ("", "Absent rails", ("Largest graded peak (µA)", "Larger IN mean (nA)", "Absent mean (nA)")),
    ):
        lines.extend([f"## {title}", "", "| Bench | Point | Complete | " + " | ".join(columns) + " |",
                      "|" + "---|" * (3 + len(columns))])
        for (bench, cid), group in groups.items():
            if not {"_l0": bench.endswith("_l0"), "_l2": ringing(bench), "": bench.startswith("seq_")}[suffix]:
                continue

            def span(scale, *keys):
                v = [max(m[k] for k in keys) * scale for m in group.values()]
                return f"{min(v):.7g} to {max(v):.7g}"

            if suffix == "_l0":
                quiet = max(abs(v) for m in group.values() for k, v in m.items() if k.startswith("signed_"))
                items = (span(1e12, "dt_r"), span(1e12, "dt_f"), span(1e12, "q_st_r", "q_st_f"),
                         span(1e3, "i_st_r", "i_st_f"), f"{quiet * 1e9:.4g}")
            elif suffix == "_l2":
                items = (span(1e12, "dt_f"), span(1, "out_min"), span(1, "out_max"))
            else:
                rail = "i_h" if "vddh" in bench else "i_l"
                items = (span(1e6, "i_in_pk", rail + "_pk"), span(1e9, "i_in_dc_on", "i_in_dc_off"),
                         span(1e9, rail + "_dc_on"))
            total = totals[bench]
            lines.append(f"| `{bench}` | `{cid}` | {len(group)}/{total} | " + " | ".join(items) + " |")
        lines.append("")
        if suffix == "_l2":
            lines += ["### Largest HV terminal voltages", "",
                      "The range covers every completed setting at the indicated point, over all HV "
                      "devices. Gate is VGS in the normal drive polarity: SOA.1 (ratified) at 27 °C, "
                      "SOA.2 (proposed) elsewhere. VDS is SOA.4–5 (proposed). A range crossing 3.30 V "
                      "leaves that grade unresolved. The P45 stress tables retain the single-run readings.", "",
                      "| Bench | Point | Terminal | Magnitude (V) | Row | Result |",
                      "|---|---|---|---|---|---|"]
            for (bench, cid), group in groups.items():
                if not bench.startswith("sw_"):
                    continue
                for metric in ("hv_gate_v", "hv_vds_v"):
                    values = [v[metric] for v in group.values()]
                    row = "SOA.4–5" if metric == "hv_vds_v" else "**SOA.1**" if "_27c_" in cid else "SOA.2"
                    verdicts = {"fail" if v > 3.30 + soa._ROUNDOFF_V else "pass" for v in values}
                    status = verdicts.pop() if len(verdicts) == 1 else "**unresolved**"
                    lines.append(f"| `{bench}` | `{cid}` | {'gate' if metric == 'hv_gate_v' else 'VDS'} | "
                                 f"{min(values):.6f} to {max(values):.6f} | {row} | {status} |")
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
