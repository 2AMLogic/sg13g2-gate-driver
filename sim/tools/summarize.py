#!/usr/bin/env python3
"""Rebuild the P45 summary and point table from append-only evidence."""

from __future__ import annotations

import argparse
import csv
import io
import json
import math
import sys
from pathlib import Path

SIM_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SIM_DIR))

from harness import corners, report, runner, soa  # noqa: E402
from tools.build_benches import benches  # noqa: E402

SUPPLIES = {2.85: 1.08, 3.00: 1.20, 3.15: 1.32}
GRID = corners.build_grid(corners.resolve_corners(["mos"]), [-40, 27, 125], list(SUPPLIES))
ROWS = {
    "t_pd_r": "TIM.1", "t_pd_f": "TIM.1", "t_rise": "TIM.2", "t_fall": "TIM.3",
    "v_hi_gap": "TIM.4", "v_lo": "TIM.4", "i_src": "DRV.1", "i_sink": "DRV.2",
    "dt_r": "DT.1", "dt_f": "DT.1", "q_st_r": "ST.1", "q_st_f": "ST.1",
    "i_st_r": "ST.2", "i_st_f": "ST.2", "vout_pre": "UVL.8", "vout_post": "UVL.8",
    "vout_uv": "UVL.8", "t_follow": "UVL.11", "out_before_gap": "precondition",
    "iq_h_in0": "IQ.1", "iq_h_in1": "IQ.1", "iq_l_in0": "IQ.2", "iq_l_in1": "IQ.2",
}


def row_name(slug, name):
    if name.startswith("signed_"):
        return "diagnostic"
    if name.startswith("out_"):
        return "§1 excursion (G1)" if slug.startswith("sw_") else "UVL.8"
    if slug.startswith("seq_"):
        return "IN.2"
    if name.startswith("v_hold_"):
        return "UVL.9"
    if slug.startswith(("pwr_", "step_")) and name in ("t_assert", "v_hi_gap", "v_lo"):
        return "UVL.10" if name == "t_assert" else "UVL.7"
    if slug.startswith("uv"):
        position = {"v_hr": 1, "v_hf": 2, "hyst": 3, "t_compl": 1, "compl_min": 1}
        if name in position:
            return f"UVL.{position[name] + (3 if slug.startswith('uvl') else 0)}"
    return ROWS.get(name, "diagnostic")


def unit(name):
    if name.startswith(("i_", "iq_", "signed_")):
        return "A"
    if name.startswith(("t_", "dt_")):
        return "s"
    return "C" if name.startswith("q_") else "V"


def fmt(value, name):
    if unit(name) == "A" and 0 < abs(value) < 1e-6:
        return f"{value * 1e9:.5g} nA"
    scale, label = {"A": (1e6, "µA") if abs(value) < 1e-3 else (1e3, "mA"),
                    "s": (1e9, "ns"), "C": (1e12, "pC"), "V": (1, "V")}[unit(name)]
    return f"{value * scale:.5g} {label}"


def limit_text(check, name):
    parts = [op + fmt(check[key], name) for key, op in
             (("min_exclusive", "> "), ("min", "≥ "), ("max", "≤ ")) if key in check]
    return ", ".join(parts) or "—"


def grade(points, checks, name):
    """Start from the requested grid, never from the subset of successful logs."""
    check = checks.get(name, {})
    for point in GRID:
        data = points.get(point.corner_id, {})
        value = data.get("measurements", {}).get(name)
        applicable = bool(check) and check.get("at_temp_c", point.temp_c) == point.temp_c
        valid = (data.get("status") == "ok" and isinstance(value, (float, int))
                 and not isinstance(value, bool) and math.isfinite(value))
        if not valid:
            verdict = "FAIL"
        elif applicable:
            result = runner.PointResult(point, "ok", {name: value})
            verdict = "FAIL" if report.evaluate_checks({name: check}, [result], {}) else "PASS"
        else:
            verdict = "RECORD"
        yield point, value, applicable, valid, verdict


STRESS_ROWS = ("SOA.1", "SOA.2", "SOA.3", "SOA.4", "SOA.5", "SOA.6", "SOA.7", "SOA.9")


def stress_rows(bundle, points, tb):
    """Cross-check the signed peak table before aggregating across the grid.
    Returns the lead sentence, the table of worst cases and the failing rows."""
    devices = soa.devices_in((bundle / "frozen" / tb["netlist"]).read_text())
    expected = {(d.name, pair) for d in devices for pair in soa.PAIRS}
    pairs = {cid: set() for cid in points}
    counts = dict.fromkeys(points, 0)
    fails = dict.fromkeys(points, 0)
    worst, failing = {}, {row: {} for row in STRESS_ROWS}
    flags = 0
    with (bundle / "stress.csv").open() as f:
        for r in csv.DictReader(f):
            cid, row = r["corner_id"], r["row"]
            pairs[cid].add((r["device"], r["pair"]))
            counts[cid] += 1
            signed, bound = float(r["signed_v"]), float(r["max_v"])
            if not math.isfinite(signed) or not math.isfinite(bound):
                raise ValueError(f"{bundle}: invalid stress peak")
            bad = abs(signed) > bound + 1e-9
            if r["status"] != ("FAIL" if bad else "PASS"):
                raise ValueError(f"{bundle}: inconsistent stress verdict at {cid}")
            # LV and HV bounds differ, so rank by the distance to the bound.
            if row not in worst or abs(signed) - bound > worst[row][0]:
                worst[row] = (abs(signed) - bound, signed, bound, r["device"], r["pair"], cid)
            flags += r["model_flag"] == "True"
            fails[cid] += bad
            if bad:
                failing[row].setdefault(cid, set()).add(r["device"])
    passed = errors = 0
    for pt in GRID:
        cid = pt.corner_id
        stress = points.get(cid, {}).get("soa", {})
        if stress.get("verdict") not in ("PASS", "FAIL"):
            errors += 1
            continue
        if (pairs[cid] != expected or counts[cid] != stress["pairs_by_bias"]
                or fails[cid] != stress["violations"]
                or stress["verdict"] != ("FAIL" if fails[cid] else "PASS")):
            raise ValueError(f"{bundle}: incomplete or inconsistent terminal table at {cid}")
        passed += not fails[cid]
    warned = sum(bool(p.get("warnings")) for p in points.values())
    lead = (f"[Terminal stress]({bundle.relative_to(SIM_DIR)}/stress.csv) passes at "
            f"{passed}/45 points. {errors} unevaluable. **{len(failing['SOA.1'])} points with "
            f"observed SOA.1 violations**. Separately, {flags} peaks exceed the PSP103 warning "
            f"thresholds and the simulator log holds warnings at {warned} points.")
    table = ["| Stress row | Status | Worst signed case | Limit | Points failing |", "|---|---|---|---|---|"]
    for row in STRESS_ROWS:
        if row in worst:
            _, signed, bound, device, pair, cid = worst[row]
            table.append(f"| {row} | {'ratified' if row == 'SOA.1' else 'proposed'} | {signed:+.4f} V "
                         f"{pair.upper()} on `{device}` (`{cid}`) | {bound:.2f} V | {len(failing[row])} |")
    return lead, table, {row: at for row, at in failing.items() if at}, errors


def load_points(bundle):
    points = {}
    expected = {pt.corner_id: pt for pt in GRID}
    for data in json.loads((bundle / "points.json").read_text()):
        cid = data["corner_id"]
        if cid in points or cid not in expected:
            raise ValueError(f"{bundle}: duplicate or foreign point {cid}")
        if any(data[k] != v for k, v in expected[cid].as_dict().items()):
            raise ValueError(f"{bundle}: wrong bias or model corner at {cid}")
        points[cid] = data
    return points


def ramp_diagnostics(points, checks):
    """Only OUT is graded. Compare the detector with the same band to expose masking."""
    low, high = checks["v_hr"]["min"], checks["v_hr"]["max"]
    valid = [p["measurements"] for p in points.values() if p["status"] == "ok"]
    if not valid:
        return "No complete ramp traces."
    if any(not 0 < m["t_event_step"] <= 1e-9 for m in valid):
        raise ValueError("unresolved UVLO threshold crossing")
    released = [m for m in valid if low <= m["v_hr"] <= high]
    trips = [m["v_det_r"] for m in valid]
    in_band = sum(low <= trip <= high for trip in trips)
    hidden = sum(m["v_det_r"] < low for m in released)
    step = max(m["t_event_step"] for m in valid)
    return (f"OUT release (`v_hr`) falls in the proposed band at {len(released)}/{len(GRID)} points. "
            f"Detector trip (`v_det_r`, diagnostic) spans {min(trips):.5g}–{max(trips):.5g} V "
            f"and falls in that band at {in_band}/{len(GRID)}. "
            f"An in-band release masks a low detector trip at {hidden} point{'s' if hidden != 1 else ''}. "
            f"The widest interval across an event is {step * 1e12:.4g} ps. "
            "[Solver comparison](ramp-convergence.md).")


def latch_comparison(measured):
    """The two forced initial shifter states, point by point (issue #3)."""
    lines = []
    for low, high in (("uvl_track", "uvl_track_on"), ("uvl_07", "uvl_07_on")):
        spans = []
        for name in ("v_hr", "v_hf"):
            both = [(measured[low].get(p.corner_id, {}).get(name), measured[high].get(p.corner_id, {}).get(name))
                    for p in GRID]
            if any(None in pair for pair in both):
                raise ValueError(f"missing {name} in {low} or {high}")
            spans.append(max(abs(a - b) for a, b in both))
        lines.append(f"- `{low}` against `{high}`: OUT release differs by at most {spans[0] * 1e6:.3g} µV "
                     f"and assertion by at most {spans[1] * 1e6:.3g} µV over all 45 points.")
    return lines


def generate():
    lines = ["# P45 grading summary (part of issue #3)", "",
             "[Every point, value, unit, limit and verdict](p45-points.csv). "
             "The grid pairs VDDH/VDDL at 2.85/1.08, 3.00/1.20 and 3.15/1.32 V. "
             "Each MOS corner applies to both libraries. The generic harness also expects "
             "2.70 and 3.30 V, outside proposed SUP.2.", "",
             "All functional limits below are **proposed**, including the §1 transient ceiling. "
             "IQ and DRV are graded only at 27 °C. Inductive DRV and ST results are diagnostic. "
             "Missing or invalid required data fail and stay in the denominator. Worst values "
             "are the measured values closest to or furthest beyond a bound.", "",
             "Every switching run uses the §2 maximum step of 100 ps, at 0 nH and in the five "
             "§5 lead setups: 2 nH or 1 nH in all three leads, and 2 nH in OUT (`lo2`), VDDH "
             "(`lh2`) or GND (`lg2`) alone. "
             "[Switching and backfeed convergence](current-convergence.md) compares both "
             "methods at selected limits and extrema. Signed current ranges are diagnostic. "
             "The grade uses positive off-leg current for ST and magnitude for IN.2.", "",
             "Only SOA.1 at its published polarity, geometry and temperature is ratified. "
             "Other terminal limits are proposed. Model flags use the PSP103 warning thresholds "
             "independently of stress grades. The JSON files retain simulator diagnostics.", "",
             "**Missing rating (IN.2, G7).** IHP publishes no pulsed or continuous injection "
             "current limit for these devices, so the IN and absent-rail currents are graded only "
             "against the proposed §3 design targets. The comparison with a sourced rating is not done.", ""]
    intro, lines = lines, []
    misses, stressed, measured = [], [], {}
    table = io.StringIO()
    writer = csv.writer(table, lineterminator="\n")
    writer.writerow(["experiment", "record", "point", "MOS HV and LV", "temp_C", "VDDH_V", "VDDL_V",
                     "measurement", "spec", "status", "value", "unit", "limit", "verdict"])
    for bench in sorted(benches(), key=lambda b: b["slug"]):
        slug = bench["slug"]
        directory = SIM_DIR / slug
        # Only a finished record can select a bundle. Never combine different runs.
        records = sorted((directory / "records").glob("*.md"))
        if not records:
            raise ValueError(f"no record for {slug}")
        record = records[-1]
        bundle = directory / "corners" / record.stem
        if (bundle / "INCOMPLETE").exists():
            raise ValueError(f"incomplete bundle {bundle}")
        tb = json.loads((bundle / "frozen" / "tb.json").read_text())
        if tb != bench["tb"] or (bundle / "frozen" / tb["netlist"]).read_text() != bench["spice"]:
            raise ValueError(f"newest record for {slug} does not match the current bench")
        points = load_points(bundle)
        measured[slug] = {cid: p["measurements"] for cid, p in points.items()}
        lines.extend([f"## `{slug}` — {tb['description']}", "",
                      f"[Record]({record.relative_to(SIM_DIR)}) · "
                      f"[Measurements]({bundle.relative_to(SIM_DIR)}/points.json)", ""])
        if tb.get("soa"):
            lead, worst_cases, failing, errors = stress_rows(bundle, points, tb)
            lines.extend([lead, "", *worst_cases, ""])
            if errors:
                stressed.append(f"| `{slug}` | every row | — | {errors} unevaluable | — |")
            for row, at in failing.items():
                names = sorted(set().union(*at.values()))
                stressed.append(f"| `{slug}` | {row} | {'ratified' if row == 'SOA.1' else 'proposed'} | "
                                f"{len(at)} | " + ", ".join(f"`{n}`" for n in names) + " |")
        if slug.startswith("uv"):
            lines.extend([ramp_diagnostics(points, tb["checks"]), ""])
        lines += ["| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |",
                  "|---|---|---|---|---|---|"]
        for name in tb["measure"]:
            check = tb["checks"].get(name, {})
            limit = limit_text(check, name)
            row = row_name(slug, name)
            results = list(grade(points, tb["checks"], name))
            for pt, value, applies, valid, verdict in results:
                h, l = pt.vdd, SUPPLIES[pt.vdd]
                if slug.startswith("seq_vddh_absent"):
                    h = 0
                if slug.startswith("seq_vddl_absent"):
                    l = 0
                writer.writerow([slug, record.stem, pt.corner_id, pt.corner.sections[0], pt.temp_c, h, l,
                                 name, row, "proposed" if applies else "record only", value, unit(name),
                                 limit if applies else "", verdict])
            if not check:
                continue
            graded = [r for r in results if r[2]]
            valid = [r for r in graded if r[3]]
            low = check.get("min", -math.inf)
            high = check.get("max", math.inf)
            worst = "missing"
            if valid:
                pt, value, *_ = max(valid, key=lambda r: max(low - r[1], r[1] - high))
                worst = f"{fmt(value, name)} (`{pt.corner_id}`)"
            passed = sum(r[4] == "PASS" for r in graded)
            if passed < len(graded):
                misses.append(f"| `{slug}` | `{name}` | {row} | {limit} | {worst} | "
                              f"FAIL at {len(graded) - passed} / {len(graded)} |")
            lines.append(f"| `{name}` | {row} | {limit} | {worst} | {passed} / {len(graded)} | "
                         f"{len(graded) - len(valid)} |")
        lines.append("")
    head = ["## Misses", "",
            f"{len(measured)} benches, {len(measured) * len(GRID)} simulations. Every graded row that "
            "does not pass at all its points is listed here. Limits are unchanged.", "",
            *(["| Bench | Measurement | Proposed row | Limit | Worst measured (point) | Verdict |",
               "|---|---|---|---|---|---|", *misses] if misses else ["No functional row misses."]), "",
            *(["| Bench | Stress row | Status | Points failing | Devices |",
               "|---|---|---|---|---|", *stressed] if stressed else ["No stress row misses."]), "",
            "## Shifter latch state left by VDDL = 0", "",
            "Each VDDL ramp runs twice with the latch forced to opposite states for the first 1 µs.", "",
            *latch_comparison(measured), ""]
    lines = intro + head + lines
    return {"p45-summary.md": "\n".join(lines), "p45-points.csv": table.getvalue()}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args(argv)
    try:
        outputs = generate()
    except (OSError, ValueError, KeyError) as exc:
        print(f"cannot rebuild P45 evidence: {exc}", file=sys.stderr)
        return 1
    for name, content in outputs.items():
        path = SIM_DIR / name
        if args.check:
            if not path.is_file() or path.read_text() != content:
                print(f"drifted: {path}", file=sys.stderr)
                return 1
        else:
            path.write_text(content)
    return 0


if __name__ == "__main__":
    sys.exit(main())
