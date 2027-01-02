#!/usr/bin/env python3
"""Grade every P45 point of every recorded experiment against its spec rows.

Reads the per-point ngspice logs of the newest record bundle of each
experiment under ``sim/<slug>/corners/<record-id>/`` (kept locally even in
``raw_evidence: local`` mode) and writes ``sim/p45-summary.md``: one row per
measurement with its spec row, ratification status, limit, the graded points
(27 C for IQ and DRV rows), the worst value and its point, and the pass/fail
verdict per point. The harness records remain the evidence; this is their
table. ``--check`` exits 1 when the committed summary is stale.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

SIM_DIR = Path(__file__).resolve().parents[1]
SUMMARY = SIM_DIR / "p45-summary.md"

#: measurement -> (spec row, ratification, graded-at-27 C only?)
ROWS = {
    "t_pd_r": ("TIM.1", "proposed", False), "t_pd_f": ("TIM.1", "proposed", False),
    "t_rise": ("TIM.2", "proposed", False), "t_fall": ("TIM.3", "proposed", False),
    "v_hi_gap": ("TIM.4", "proposed", False), "v_lo": ("TIM.4", "proposed", False),
    "i_src": ("DRV.1", "proposed", True), "i_sink": ("DRV.2", "proposed", True),
    "dt_r": ("DT.1", "proposed", False), "dt_f": ("DT.1", "proposed", False),
    "q_st_r": ("ST.1", "proposed", False), "q_st_f": ("ST.1", "proposed", False),
    "i_st_r": ("ST.2", "proposed", False), "i_st_f": ("ST.2", "proposed", False),
    "out_min": ("section 1 output excursion", "ratified", False),
    "out_max_gap": ("section 1 output excursion", "ratified", False),
    "iq_h_in0": ("IQ.1", "proposed", True), "iq_h_in1": ("IQ.1", "proposed", True),
    "iq_l_in0": ("IQ.2", "proposed", True), "iq_l_in1": ("IQ.2", "proposed", True),
    "v_hr_h": ("UVL.1", "proposed", False), "v_hf_h": ("UVL.2", "proposed", False),
    "hyst_h": ("UVL.3", "proposed", False),
    "v_hr_l": ("UVL.4", "proposed", False), "v_hf_l": ("UVL.5", "proposed", False),
    "hyst_l": ("UVL.6", "proposed", False),
    "t_assert": ("UVL.10", "proposed", False), "t_compl": ("UVL.1/UVL.4 release completion", "proposed", False),
    "compl_min": ("UVL.1/UVL.4 release completion", "proposed", False),
    "vout_pre": ("UVL.8", "proposed", False), "vout_post": ("UVL.8", "proposed", False),
    "out_max": ("UVL.8", "proposed", False),
    "i_in_pk": ("IN.2 backfeed", "proposed", False), "i_l_pk": ("IN.2 backfeed", "proposed", False),
    "i_h_pk": ("IN.2 backfeed", "proposed", False),
    "i_in_dc_on": ("IN.2 backfeed", "proposed", False), "i_in_dc_off": ("IN.2 backfeed", "proposed", False),
    "i_l_dc_on": ("IN.2 backfeed", "proposed", False), "i_h_dc_on": ("IN.2 backfeed", "proposed", False),
}
UNITS = {"t_": "s", "q_": "C", "i_": "A", "dt_": "s"}
_M = re.compile(r"^\s*m_(\w+)\s*=\s*([-+]?[0-9.]+(?:[eE][-+]?[0-9]+)?)\s*$", re.M)


def unit(name: str) -> str:
    if name.startswith(("v_", "vout", "hyst", "out_m", "compl", "v_hi", "v_lo")):
        return "V"
    for prefix, u in UNITS.items():
        if name.startswith(prefix):
            return u
    return ""


def fmt(value: float, name: str) -> str:
    u = unit(name)
    if u == "A":
        return f"{value * 1e3:.3g} mA" if abs(value) >= 1e-3 else f"{value * 1e6:.3g} uA"
    if u == "s":
        return f"{value * 1e9:.3g} ns"
    if u == "C":
        return f"{value * 1e12:.3g} pC"
    return f"{value:.3g} V"


def newest_bundle(slug_dir: Path) -> Path | None:
    bundles = sorted(p for p in (slug_dir / "corners").glob("*/") if (p / "frozen").is_dir())
    return bundles[-1] if bundles else None


def limit_text(check: dict) -> str:
    lo, hi = check.get("min"), check.get("max")
    if lo is not None and hi is not None:
        return f"{lo:g} .. {hi:g}"
    return f">= {lo:g}" if lo is not None else f"<= {hi:g}"


def load_points(bundle: Path) -> list[dict]:
    points = []
    for log in sorted(bundle.glob("*_*.log")):
        if log.name.startswith(("batch-", "klt-")):
            continue
        corner_id = log.stem
        m = re.match(r"(\w+)_(-?\d+)c_([\d.]+)v", corner_id)
        if not m:
            continue
        meas = {k: float(v) for k, v in _M.findall(log.read_text(errors="replace"))}
        points.append({"id": corner_id, "corner": m.group(1), "temp": int(m.group(2)),
                       "vddh": float(m.group(3)), "m": meas, "log": log})
    return points


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args(argv)
    out = ["# P45 grading summary (issue #3)", "",
           "Derived from the newest record bundle of each experiment under `sim/<slug>/records/` "
           "(per-point logs, read by `sim/tools/summarize.py`). Ratified rows: the section-1 "
           "output excursion and SOA.1; every other row is a **proposed** target (spec status table). "
           "LL/NOM/HH are `VDDH`/`VDDL` = 2.85/1.08, 3.00/1.20, 3.15/1.32 V. "
           "The harness's generic +/-10 % supply check names 2.70/3.30 V, which the proposed SUP.2 window excludes.", ""]
    any_data = False
    for slug_dir in sorted(SIM_DIR.glob("*/")):
        bundle = newest_bundle(slug_dir)
        if bundle is None or slug_dir.name == "smoke":
            continue
        tb = json.loads((bundle / "frozen" / "tb.json").read_text())
        checks = tb.get("checks") or {}
        points = load_points(bundle)
        if not points or not checks:
            continue
        any_data = True
        record = sorted((slug_dir / "records").glob("*.md"))
        out += [f"## `{slug_dir.name}` — {tb['description']}", "",
                f"Record: `{record[-1].name if record else '(none)'}`; points: {len(points)}.", "",
                "| Measurement | Spec row | Status | Limit | Worst (point) | Pass / graded |", "|---|---|---|---|---|---|"]
        rail = "_h" if slug_dir.name.startswith("uvh") else "_l" if slug_dir.name.startswith("uvl") else ""
        for name, check in checks.items():
            key = name + rail if (name + rail) in ROWS else name
            row, status, grade27 = ROWS.get(key, ("(unmapped)", "proposed", False))
            lo, hi = check.get("min"), check.get("max")
            graded = [p for p in points if name in p["m"] and (not grade27 or p["temp"] == 27)]
            def ok(p):
                v = p["m"][name]
                return (lo is None or v >= lo) and (hi is None or v <= hi)
            passed = sum(1 for p in graded if ok(p))
            def excess(p):
                v = p["m"][name]
                return max(lo - v if lo is not None else float("-inf"), v - hi if hi is not None else float("-inf"))
            worst = max(graded, key=excess) if graded else None
            wtext = f"{fmt(worst['m'][name], name)} ({worst['id']})" if worst else "missing"
            lim = limit_text(check) + (" A" if unit(name) == "A" else " s" if unit(name) == "s" else "")
            out.append(f"| `{name}` | {row} | {status} | {lim} | {wtext} | {passed} / {len(graded)} |")
        out.append("")
    if not any_data:
        out.append("(No record bundles with per-point logs found.)")
    text = "\n".join(out) + "\n"
    if args.check:
        if not SUMMARY.is_file() or SUMMARY.read_text() != text:
            print("drifted: sim/p45-summary.md (run python3 sim/tools/summarize.py)", file=sys.stderr)
            return 1
        return 0
    SUMMARY.write_text(text)
    print(SUMMARY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
