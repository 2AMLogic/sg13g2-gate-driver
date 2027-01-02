#!/usr/bin/env python3
"""Solver cross-check of the power-sequence, step and hold benches."""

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

CSV = SIM_DIR / "sequence-convergence.csv"
REPORT = SIM_DIR / "sequence-convergence.md"
KEY = ("bench", "point", "setting")
SOURCE = ("ngspice", "commit", "deck_sha256", "scoring_sha256")
STRESS = ("SOA.1", "SOA.2", "SOA.5", "SOA.7")
#: The largest stress peaks and the slowest assertions of the P45 records.
POINTS = {
    "pwr_lfirst_us_tog": ("ff_27c_3.15v", "ff_125c_3.15v", "sf_-40c_3.15v"),
    "pwr_hfirst_us_tog": ("ff_27c_3.15v",),
    "pwr_hfirst_us_lo3": ("ss_-40c_3.15v",),
    "pwr_hfirst_us_hi7": ("fs_125c_3.15v", "fs_27c_3.15v"),
    "pwr_lfirst_ms_lo": ("sf_-40c_3.15v", "ss_27c_3.15v"),
    "pwr_lfirst_ms_hi": ("ss_-40c_2.85v", "ff_125c_3.15v"),
    "pwr_hfirst_ms_hi": ("ss_-40c_2.85v", "fs_27c_3.15v"),
    "pwr_both_ms_hi": ("fs_125c_3.15v", "ss_-40c_3.15v"),
    "step_vddh_hi": ("fs_125c_2.85v", "ss_-40c_3.15v"),
    "step_vddl_hi": ("ss_125c_2.85v",),
    "hold_5ma": ("ss_125c_2.85v", "ff_27c_3.15v"),
}


def baseline_setting(tb):
    return "gear"


def variants(tb):
    """The P45 deck, the other integrator, and Gear with a halved step ceiling,
    half the relative tolerance and a third of the truncation tolerance."""
    yield "gear", tb
    options = {k: v for k, v in (o.split("=") for o in tb.options)}
    words = tb.analyses[0].split()
    unit = words[-1].lstrip("0123456789.")
    half = f"{float(words[-1].removesuffix(unit)) / 2:g}{unit}"
    fine = {**options, "reltol": "5e-5", "trtol": "0.3" if "trtol" in options else "2"}
    for label, changed, step in (("trap", {**options, "method": "trap"}, words[-1]), ("gear-fine", fine, half)):
        yield label, dataclasses.replace(tb, options=tuple(f"{k}={v}" for k, v in changed.items()),
                                         analyses=(" ".join([*words[:-1], step]), *tb.analyses[1:]))


def cases():
    grid = {p.corner_id: p for p in summarize.GRID}
    for bench, ids in POINTS.items():
        tb = testbench.load(SIM_DIR / bench)
        record = max((SIM_DIR / bench / "records").glob("*.md"))
        bundle = SIM_DIR / bench / "corners" / record.stem
        points = summarize.load_points(bundle)
        with (bundle / "stress.csv").open() as f:
            rows = [r for r in csv.DictReader(f) if r["corner_id"] in ids]
        for cid in ids:
            points[cid]["measurements"].update(peaks(r for r in rows if r["corner_id"] == cid))
            for setting, variant in variants(tb):
                yield (bench, cid, setting), variant, grid[cid], points[cid] if setting == "gear" else None


def peaks(rows):
    """Largest HV magnitude in each stress row."""
    found = {}
    for r in rows:
        if "_hv_" in r["model"] and r["row"] in STRESS:
            found[r["row"]] = max(found.get(r["row"], 0.0), abs(float(r["signed_v"])))
    return found


def metrics(tb, temp_c):
    return (*tb.checks, *(s for s in STRESS if s != ("SOA.2" if temp_c == 27 else "SOA.1")))


def collect(directory):
    models = ramp_convergence.pinned_deck_pdk()
    rows = []
    files = set(directory.rglob("*.json"))
    for key, tb, pt, base in cases():
        row = dict(zip(KEY, key))
        if base is not None:
            values, scoring, status = base["measurements"], base["scoring"], base["status"]
        else:
            folder = directory / key[0] / key[2]
            result, = fleet.load_results(tb, models, [pt], folder)
            files.remove(folder / f"{pt.corner_id}.json")
            values, scoring, status = result.measurements, result.scoring, result.status
            if status != "ok" and "Timestep too small" in result.message:
                rows.append({**row, **scoring, "status": "step failure"})  # no partial reading
                continue
            if status == "ok":
                values = {**values, **peaks(result.soa["results"])}
        if status != "ok":
            raise ValueError(f"{key}: incomplete simulation")
        rows.append({**row, **scoring, "status": "ok", **{k: values[k] for k in metrics(tb, pt.temp_c)}})
    if files:
        raise ValueError(f"unexpected case {next(iter(files))}")
    columns = sorted(set().union(*rows) - set(KEY + SOURCE + ("status",)))
    data = io.StringIO()
    writer = csv.DictWriter(data, (*KEY, "status", *columns, *SOURCE), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return data.getvalue()


def grades(tb, pt, values):
    """Every functional and stress verdict of one run."""
    checks = dict(tb.checks)
    point = runner.PointResult(pt, "ok", {k: values[k] for k in checks})
    failed = {f["measurement"] for f in report.evaluate_checks(checks, [point], {})}
    return failed | {s for s in STRESS if s in values and values[s] > (0.30 if s == "SOA.7" else 3.30) + 1e-9}


def validate(rows):
    """Every planned run, current decks and scoring, and baselines that match P45."""
    pending = {key: rest for key, *rest in cases()}
    models = ramp_convergence.pinned_deck_pdk()
    groups, versions = {}, set()
    for row in rows:
        key = tuple(row[k] for k in KEY)
        if key not in pending:
            raise ValueError(f"unexpected or duplicate case {key}")
        tb, pt, base = pending.pop(key)
        fleet.validate_source(tb, models, pt, row, key)
        versions.add(row["ngspice"])
        group = groups.setdefault(key[:2], {})
        names = metrics(tb, pt.temp_c)
        if row["status"] == "step failure" and base is None:
            if any(row[k] for k in names):
                raise ValueError(f"stopped run with readings {key}")
            continue
        values = {k: float(row[k]) for k in names}
        if row["status"] != "ok" or not all(map(math.isfinite, values.values())):
            raise ValueError(f"incomplete measurement {key}")
        if base is not None and (any(base["measurements"][k] != v for k, v in values.items())
                                 or any(row[k] != base["scoring"][k] for k in SOURCE)):
            raise ValueError(f"P45 baseline mismatch {key}")
        group[key[2]] = values, grades(tb, pt, values)
    if pending:
        raise ValueError(f"missing {len(pending)} cases, first {next(iter(pending))}")
    if len(versions) != 1 or toolchain.check(models.version, versions.pop(), sys.version.split()[0]):
        raise ValueError("mixed or unpinned simulator versions")
    return groups


def render(data):
    rows = list(csv.DictReader(io.StringIO(data)))
    groups = validate(rows)
    compared = [g for g in groups.values() if len(g) > 1]
    agree = sum(len({frozenset(failed) for _, failed in g.values()}) == 1 for g in compared)
    completed = sum(map(len, groups.values()))
    stopped = ("" if completed == len(rows) else
               " The others stopped with \"Timestep too small\" and contribute no reading.")
    lines = ["# Power-sequence, step and hold convergence", "",
             f"Runs agree on every functional and stress grade at {agree} of the {len(compared)} compared points. "
             f"Of {len(rows)} [solver cases](sequence-convergence.csv), {completed} completed.{stopped}", "",
             "The P45 deck uses Gear. `trap` repeats it with trapezoidal integration. `gear-fine` halves the "
             "step ceiling and reltol, and lowers trtol from 1 to 0.3 at 1 V/ms and from 7 to 2 elsewhere. "
             "Peaks are the largest HV magnitudes in each stress row. SOA.1 (ratified) applies at 27 °C and "
             "SOA.2 elsewhere. Ranges cover the completed runs.", "",
             "| Bench | Point | Completed | `t_assert` (ns) | SOA.1 or SOA.2 (V) | SOA.5 (V) | SOA.7 (V) | Grades differ |",
             "|" + "---|" * 8]
    detail = []
    for (bench, cid), group in groups.items():
        def span(name, scale=1, digits=5):
            found = [v[name] * scale for v, _ in group.values() if name in v]
            return f"{min(found):.{digits}f} to {max(found):.{digits}f}" if found else "—"
        failed = [f for _, f in group.values()]
        differ = set().union(*failed) - set.intersection(*failed)
        gate = "SOA.1" if "_27c_" in cid else "SOA.2"
        lines.append(f"| `{bench}` | `{cid}` | {', '.join(group)} | {span('t_assert', 1e9, 2)} | "
                     f"{gate}: {span(gate)} | {span('SOA.5')} | {span('SOA.7')} | "
                     f"{', '.join(sorted(differ)) or 'no'} |")
        detail += [f"| `{bench}` | `{cid}` | {name} | "
                   + " | ".join(f"{v[name]:.5f}" if name in v else "—" for v in
                                (group.get(k, ({}, ()))[0] for k in ("gear", "gear-fine", "trap"))) + " |"
                   for name in sorted(differ)]
    if detail:
        lines += ["", "## Grades that differ", "", "| Bench | Point | Row | gear (P45) | gear-fine | trap |",
                  "|---|---|---|---|---|---|", *detail]
    return "\n".join(lines) + "\n"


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
