#!/usr/bin/env python3
"""Render the gate-driver benches under ``sim/<slug>/testbench/``.

Every bench is a flat netlist fragment = the DUT (``design/gate_driver.spice``,
the ``klt netlist`` output of ``design/gate_driver.sch``, comments stripped)
followed by the bench's own stimulus and probe sources. The sim harness
(``sim/harness``) sweeps each bench over the PVT grid; the flat shape is what
``harness.soa`` needs to score every device.

``python3 sim/tools/build_benches.py [--check]`` rewrites (or verifies) the
committed ``<slug>.spice`` / ``tb.json`` pairs. ``--check`` exits 1 on drift.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

SIM_DIR = Path(__file__).resolve().parents[1]
REPO_ROOT = SIM_DIR.parent
DUT_NETLIST = REPO_ROOT / "design" / "gate_driver.spice"

#: P45 supply pairing (spec target-spec.md section 2): LL (2.85, 1.08),
#: NOM (3.00, 1.20), HH (3.15, 1.32) -- exact for the three points.
VDDL_OF_VDDH = "1.2+0.8*(vdd_val-3.0)"
NOMINAL_VDDH = 3.0
VDDH_TOL = 0.05


# Split VGS, VDS and body pairs by bias in harness.soa. All four families
# have the same numerical rules, with a different oxide limit for LV.
def bounds(limit):
    return {
        pair: {"max_v": limit, "basis": basis}
        for pair, basis in {
            "vgs": "SOA.1 at published conditions, otherwise SOA.2 or reverse SOA.9",
            "vgd": "SOA.3 proposed", "vgb": "SOA.3 proposed",
            "vds": "SOA.4 zero bias or SOA.5 working limit, proposed",
            "vbs": "SOA.6 reverse, proposed", "vbd": "SOA.6 reverse, proposed",
        }.items()
    }


SOA_BOUNDS = {f"sg13_{family}_{mos}": bounds(limit)
              for family, limit in (("hv", 3.3), ("lv", 1.65)) for mos in ("nmos", "pmos")}


SW_CHECKS = {
    "t_pd_r": {"min_exclusive": 0, "max": 20e-9, "description": "TIM.1 (proposed) rising propagation delay <= 20 ns"},
    "t_pd_f": {"min_exclusive": 0, "max": 20e-9, "description": "TIM.1 (proposed) falling propagation delay <= 20 ns"},
    "t_rise": {"min_exclusive": 0, "max": 18e-9, "description": "TIM.2 (proposed) 10-90 % rise <= 18 ns"},
    "t_fall": {"min_exclusive": 0, "max": 18e-9, "description": "TIM.3 (proposed) 90-10 % fall <= 18 ns"},
    "v_hi_gap": {"min": -0.05, "description": "TIM.4 (proposed) high level >= VDDH - 50 mV"},
    "v_lo": {"max": 0.05, "description": "TIM.4 (proposed) low level <= 50 mV"},
    "dt_r": {"min": 0.5e-9, "max": 5e-9, "description": "DT.1 (proposed) dead-time 0.5..5 ns, rising IN edge"},
    "dt_f": {"min": 0.5e-9, "max": 5e-9, "description": "DT.1 (proposed) dead-time 0.5..5 ns, falling IN edge"},
    "q_st_r": {"max": 0.15e-9, "description": "ST.1 (proposed) shoot-through charge <= 0.15 nC, rising IN edge"},
    "q_st_f": {"max": 0.15e-9, "description": "ST.1 (proposed) shoot-through charge <= 0.15 nC, falling IN edge"},
    "i_st_r": {"max": 50e-3, "description": "ST.2 (proposed) shoot-through peak <= 50 mA, rising IN edge"},
    "i_st_f": {"max": 50e-3, "description": "ST.2 (proposed) shoot-through peak <= 50 mA, falling IN edge"},
    "out_min": {"min": -0.15, "description": "section 1 (proposed, G1) output excursion >= -0.15 V"},
    "out_max_gap": {"max": 0.15, "description": "section 1 (proposed, G1) output excursion <= VDDH + 0.15 V"},
    "out_max": {"max": 3.30, "description": "section 1 (proposed, G1) OUT relative to GND <= 3.30 V"},
    "i_src": {"min": 0.150, "at_temp_c": 27, "description": "DRV.1 (proposed) peak source current"},
    "i_sink": {"min": 0.200, "at_temp_c": 27, "description": "DRV.2 (proposed) peak sink current"},
}


def dut_lines() -> list[str]:
    text = DUT_NETLIST.read_text()
    lines = []
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("*") or stripped.startswith(".end"):
            continue
        lines.append(line.rstrip())
    if not any(l.startswith("X") for l in lines):
        raise SystemExit(f"{DUT_NETLIST} holds no devices")
    return lines


def dut_block() -> str:
    return "\n".join([
        "* ---- DUT: design/gate_driver.spice (klt netlist of design/gate_driver.sch) ----",
        *dut_lines(),
    ])


def supplies(vddh: str = "0", gnd: str = "0", decoupling: bool = False) -> list[str]:
    """Supply and return leads. The switching load adds the OUT lead. The board
    network (decoupling, 20 mOhm per rail lead) is in every inductive run."""
    lines = ["VH vddh_b 0 dc 'vdd_val'", "VL vddl 0 dc 'vddl_val'", "VGND vss_b 0 dc 0"]
    if not decoupling:
        return [*lines, "VH0 vddh vddh_b 0", "VG0 vss vss_b 0"]
    return [
        *lines,
        "VLH0 vddh_b vddh_l 0" if vddh == "0" else f"LH vddh_b vddh_l {vddh}",
        "VLG0 vss_b vss_l 0" if gnd == "0" else f"LG vss_b vss_l {gnd}",
        "RHP vddh_l vddh_r 0.02",
        "RGP vss_l vss_r 0.02",
        "VH0 vddh vddh_r 0",
        "VG0 vss vss_r 0",
        "LESL vddh_b cb 1n",
        "CBOARD cb vss_b 100n",
    ]


def transient(slug, lines, description, profile, analysis, measurements, checks, options=(),
              point_params=None):
    """One solver trace for both the functional rows and every stress screen."""
    return {
        "slug": slug, "spice": "\n".join(lines) + "\n",
        "tb": {
            "name": slug, "netlist": f"{slug}.spice", "description": description,
            "claim": "Evaluate the proposed functional limits and section 5 stress at P45.",
            "nominal_supply_v": NOMINAL_VDDH, "supply_tolerance": VDDH_TOL,
            "temperatures_c": [-40, 27, 125], "corners": ["mos"],
            "params": {"vddl_val": VDDL_OF_VDDH}, **({"point_params": point_params} if point_params else {}),
            "analyses": [analysis],
            **({"options": list(options)} if options else {}),
            "measure": {name: "@trace" for name in measurements}, "checks": checks,
            "soa": {"bounds": SOA_BOUNDS, "profile": profile},
            "evidence": {"record_kind": "corner-matrix", "data_provenance":
                         "ngspice transient, solver samples from startup. PSP103 SWSOA=0. "
                         "All resistors ideal, no resistor variation."},
        },
    }


# Spec §2 caps the actual solver step (tmax, the last tran argument).
SWITCHING_TRAN = "tran 0.1n 3.01u 0 100p"
CURRENT_OPTIONS = ("method=gear", "reltol=1e-4", "chgtol=1e-18")


def signed_range(tb, name, source, window):
    """Retain both polarities to expose ringing hidden by magnitude grading."""
    for op in ("min", "max"):
        key = f"signed_{name}_{op}"
        tb["analyses"].append(f"meas tran {key} {op} i({source}) {window}")
        tb["measure"][key] = key


#: Section 5 lead setups: (OUT, VDDH, GND).
LEADS = {"l0": ("0", "0", "0"), "l2": ("2n", "2n", "2n"), "l1": ("1n", "1n", "1n"),
         "lo2": ("2n", "0", "0"), "lh2": ("0", "2n", "0"), "lg2": ("0", "0", "2n")}


def switching(slug: str, low: str, high: str, leads: tuple[str, str, str]) -> dict:
    out, vddh, gnd = leads
    ringing = any(l != "0" for l in leads)
    desc = f"Switching, IN {low} <-> {high}, {'/'.join(leads)} H in OUT/VDDH/GND leads, 1.0 nF."
    lines = [
        f"* {slug}: {desc}",
        "* Third cycle at 1 MHz, 50 % duty, 1 ns edges.",
        dut_block(),
        *supplies(vddh, gnd, decoupling=ringing),
        f"VIN in 0 pulse('{low}' '{high}' 0 1n 1n 499n 1u)",
        *(["VCL out cl 0"] if out == "0" else [f"LOUT out load {out}", "VCL load cl 0"]),
        "CCL cl 0 1.0n",
    ]
    # Ringing currents and charge are diagnostic only (section 4).
    checks = {k: v for k, v in SW_CHECKS.items()
              if not ringing or not k.startswith(("i_", "q_"))}
    pins = [f"{pin}_{extreme}" for pin in ("vddh", "vddl", "in") for extreme in ("min", "max")]
    if ringing:
        # Make the local truncation error track the on-die ringing as well
        # as the load capacitor behind LOUT. The followers draw no current.
        probes = ("pg", "ngf", "out", "vss", "vddh")
        for node in probes:
            lines.extend([f"E{node} rep_{node} 0 {node} 0 1", f"C{node} rep_{node} 0 1n"])
        # Give the ideal followers a DC load so the branch-current convergence
        # test has a nonzero reference even after the replicas stop slewing.
        lines.extend(f"I{node} rep_{node} 0 1m" for node in probes)
        return transient(slug, lines, desc, "switching", SWITCHING_TRAN,
                         [*SW_CHECKS, *pins], checks, ("method=gear", "reltol=1e-4", "chgtol=1e-14"))
    bench = transient(slug, lines, desc, "switching", SWITCHING_TRAN,
                      [*SW_CHECKS, *pins], checks, CURRENT_OPTIONS)
    # Diagnostic subwindows only. ST.1 and ST.2 still use the full half-cycle.
    signed_range(bench["tb"], "vsn", "vsn", "from=2100.5n to=2400.5n")
    signed_range(bench["tb"], "vsp", "vsp", "from=2600.5n to=2900.5n")
    return bench


IQ_ANALYSES = [
    "tran 10n 40.01u 0 10n",
    "meas tran iq_h_in0 avg i(vh0) from=19u to=20u",
    "meas tran iq_l_in0 avg i(vl) from=19u to=20u",
    "meas tran iq_h_in1 avg i(vh0) from=39u to=40u",
    "meas tran iq_l_in1 avg i(vl) from=39u to=40u",
    "meas tran v_out_open find v(out) at=39.9u",
]

IQ_CHECKS = {
    "iq_h_in0": {"at_temp_c": 27, "max": 60e-6, "description": "IQ.1 (proposed) static VDDH current, IN = 0, <= 60 uA (graded at 27 C)"},
    "iq_h_in1": {"at_temp_c": 27, "max": 60e-6, "description": "IQ.1 (proposed) static VDDH current, IN = VDDL, <= 60 uA (graded at 27 C)"},
    "iq_l_in0": {"at_temp_c": 27, "max": 10e-6, "description": "IQ.2 (proposed) static VDDL current, IN = 0, <= 10 uA (graded at 27 C)"},
    "iq_l_in1": {"at_temp_c": 27, "max": 10e-6, "description": "IQ.2 (proposed) static VDDL current, IN = VDDL, <= 10 uA (graded at 27 C)"},
}


def iq() -> dict:
    slug = "iq"
    lines = [
        f"* {slug}: static supply currents, OUT open, UVLO released; IN = 0 for 20 us, then IN = VDDL.",
        dut_block(),
        *supplies(),
        "VIN in 0 pulse('0' 'vddl_val' 20u 1n 1n 100u 200u)",
    ]
    return {
        "slug": slug,
        "spice": "\n".join(lines) + "\n",
        "tb": {
            "name": slug, "netlist": f"{slug}.spice",
            "description": "Static VDDH and VDDL current with OUT open, both input states.",
            "claim": "IQ.1-2 (proposed) at 27 C; -40 and 125 C values are recorded, not graded.",
            "nominal_supply_v": NOMINAL_VDDH, "supply_tolerance": VDDH_TOL,
            "temperatures_c": [-40, 27, 125], "corners": ["mos"],
            "params": {"vddl_val": VDDL_OF_VDDH},
            "analyses": IQ_ANALYSES,
            "measure": {k: f"-{k}" for k in IQ_CHECKS},
            "checks": IQ_CHECKS,
            "evidence": {"record_kind": "corner-matrix",
                         "data_provenance": "ngspice transient, mean over the last 1 us after 20 us settling"},
        },
    }


RAMP_CHECKS_H = {
    "v_hr": {"min": 2.40, "max": 2.70, "description": "UVL.1 (proposed) VDDH rising release 2.40..2.70 V"},
    "v_hf": {"min": 2.20, "max": 2.55, "description": "UVL.2 (proposed) VDDH falling assert 2.20..2.55 V"},
    "hyst": {"min": 0.12, "max": 0.35, "description": "UVL.3 (proposed) VDDH hysteresis 120..350 mV"},
    "t_compl": {"max": 10e-6, "description": "UVL.1 release completion within 10 us"},
    "compl_min": {"min": 0.0, "description": "release completion: V(OUT) stays >= 0.5 VDDH until the falling ramp"},
    "vout_pre": {"max": 0.20, "description": "UVL.8 (proposed) OUT <= 0.20 V before release"},
    "vout_post": {"max": 0.20, "description": "UVL.8 (proposed) OUT <= 0.20 V after the assertion window"},
}
RAMP_CHECKS_L = {
    "v_hr": {"min": 0.85, "max": 1.00, "description": "UVL.4 (proposed) VDDL rising release 0.85..1.00 V"},
    "v_hf": {"min": 0.70, "max": 0.88, "description": "UVL.5 (proposed) VDDL falling assert 0.70..0.88 V"},
    "hyst": {"min": 0.12, "max": 0.25, "description": "UVL.6 (proposed) VDDL hysteresis 120..250 mV"},
    "t_compl": {"max": 10e-6, "description": "UVL.4 release completion within 10 us"},
    "compl_min": {"min": 0.0, "description": "release completion: V(OUT) stays >= 0.5 VDDH until the falling ramp"},
    "vout_pre": {"max": 0.20, "description": "UVL.8 (proposed) OUT <= 0.20 V before release"},
    "vout_post": {"max": 0.20, "description": "UVL.8 (proposed) OUT <= 0.20 V after the assertion window"},
}


#: Ramp solver settings, chosen by sim/tools/ramp_convergence.py.
RAMP_MAX_STEP = "2u"
RAMP_OPTIONS = ("method=gear", "trtol=0.1", "reltol=1e-4", "chgtol=1e-18")
RAMP_MONITORS = ("a", "b", "pg", "ngf", "out", "u", "uvok", "uhqb", "ulq",
                 "ulok", "uhq", "inb", "in2", "ng", "pgb")


def monitors(capacitance="10p", load=False, nodes=None) -> list[str]:
    """Copies of fast nodes on capacitors, so ngspice's truncation error control
    shortens its steps around their transitions. Unity-gain sources isolate
    them completely from the DUT. ``load`` draws 1 mA from each source, so its
    branch current converges against a nonzero reference in quiet intervals."""
    return [card for node in nodes or RAMP_MONITORS for card in
            (f"E{node} rep_{node} 0 {node} 0 1", f"C{node} rep_{node} 0 {capacitance}",
             *([f"I{node} rep_{node} 0 1m"] if load else []))]


def latch_preset(state: str) -> list[str]:
    """Force the level-shifter latch (a low, b high for ``high``) from the operating
    point on. The 10 mS decays with a 0.2 us time constant, to 0.1 nS at 3.7 us and
    V(VDDL) = 3.7 mV. It has no corner in time, because ngspice restarts its step
    control there and stops in the high state."""
    up, down = ("b", "a") if state == "high" else ("a", "b")
    return [f"BPRU {up} 0 i='10m*exp(-time/0.2u)*(v({up})-v(vddh))'",
            f"BPRD {down} 0 i='10m*exp(-time/0.2u)*v({down})'"]


def ramp(slug: str, rail: str, in_src: str, in_desc: str, shifter: str = "") -> dict:
    """``shifter`` forces the initial latch state a/b. The undervoltage reset
    must make the rest of the trace independent of it."""
    high = rail == "VDDH"
    param = "vdd_val" if high else "vddl_val"
    # Both slopes are exactly 1 V/ms. The falling ramp starts at a common
    # time after a dwell even at HH. Keep the final zero-rail interval.
    start, stop = (3.3, 6.6) if high else (1.5, 3.0)
    pulse = (f"pwl(0 0 '{param}*1m' '{param}' {start}m '{param}' "
             f"'({start}+{param})*1m' 0 {stop}m 0)")
    desc = f"{rail} UVLO threshold ramp at 1 V/ms, IN = {in_desc}, 1.0 nF load."
    if shifter:
        desc += f" Level shifter starts {shifter}."
    preset = latch_preset(shifter) if shifter else []
    lines = [
        f"* {slug}: {desc}", dut_block(), *preset,
        "VH vddh 0 " + (pulse if high else "dc 'vdd_val'"),
        "VL vddl 0 " + ("dc 'vddl_val'" if high else pulse),
        "VGND vss 0 dc 0", f"BIN in 0 {in_src}", "VCL out cl 0", "CCL cl 0 1.0n",
    ]
    lines += monitors()
    checks = dict(RAMP_CHECKS_H if high else RAMP_CHECKS_L)
    # UVL.10 needs a separate 1 V/us step to the point-specific threshold
    # minus 0.3 V. Retain the slow-ramp delay without claiming that test.
    return transient(slug, lines, desc, rail.lower(), f"tran 0.25u {stop}m 0 {RAMP_MAX_STEP}",
                     [*checks, "t_assert", "t_release", "t_falling", "v_det_r", "v_det_f", "v_ba_det", "t_event_step"],
                     checks, RAMP_OPTIONS)


SEQ_CHECKS_ABS = {
    "out_max": {"max": 0.20, "description": "UVL.8 (proposed) OUT <= 0.20 V while a rail is absent"},
    "i_in_pk": {"max": 1e-3, "description": "IN.2 (proposed) pulse peak into or out of IN <= 1 mA"},
    "i_l_pk": {"max": 1e-3, "description": "IN.2 (proposed) pulse peak out of the macro into the absent VDDL source <= 1 mA"},
    "i_h_pk": {"max": 1e-3, "description": "IN.2 (proposed) pulse peak out of the macro into the absent VDDH source <= 1 mA"},
    "t_in_over": {"max": 5e-9, "description": "IN.2 (proposed) time above 5 uA per IN edge, IN <= 5 ns"},
    "t_l_over": {"max": 5e-9, "description": "IN.2 (proposed) time above 5 uA per IN edge, absent VDDL source <= 5 ns"},
    "t_h_over": {"max": 5e-9, "description": "IN.2 (proposed) time above 5 uA per IN edge, absent VDDH source <= 5 ns"},
    "i_in_dc_on": {"max": 5e-6, "description": "IN.2 (proposed) settled current into or out of IN, present rail at its supply value, <= 5 uA"},
    "i_in_dc_off": {"max": 5e-6, "description": "IN.2 (proposed) settled current into or out of IN, present rail at 0 V, <= 5 uA"},
    "i_l_dc_on": {"max": 5e-6, "description": "IN.2 (proposed) settled current into the absent VDDL source, VDDH at its supply value, <= 5 uA"},
    "i_l_dc_off": {"max": 5e-6, "description": "IN.2 (proposed) settled current into the absent VDDL source, VDDH at 0 V, <= 5 uA"},
    "i_h_dc_on": {"max": 5e-6, "description": "IN.2 (proposed) settled current into the absent VDDH source, VDDL at its supply value, <= 5 uA"},
    "i_h_dc_off": {"max": 5e-6, "description": "IN.2 (proposed) settled current into the absent VDDH source, VDDL at 0 V, <= 5 uA"},
}


def rail_absent(slug: str, absent: str, level: str, rate: str) -> dict:
    """Rail-absent sequencing (spec section 3): one rail cycles while the other
    is held at 0 V; OUT must stay low and nothing may backfeed."""
    in_desc = {"lo": "0 V held", "hi": "1.32 V held", "toggle": "0 <-> 1.32 V at 1 MHz, 1 ns edges"}[level]
    desc = f"{absent} held at 0 V while the other rail cycles at 1 V/{rate}; IN = {in_desc}."
    lost, kept, top = ("l", "h", "vdd_val") if absent == "VDDL" else ("h", "l", "vddl_val")
    # Ramp up from 0, dwell to ``fall``, ramp down, then hold 0 V to ``end``.
    fall, end = (5, 10) if absent == "VDDL" else (3, 6)
    unit = {"us": "u", "ms": "m"}[rate]
    lines = [f"* {slug}: {desc}", dut_block(),
             f"VSW vdd{kept}_b 0 pwl(0 0 '{top}*1{unit}' '{top}' {fall}{unit} '{top}' '({fall}+{top})*1{unit}' 0 {end}{unit} 0)",
             f"V{kept.upper()}S vdd{kept}_b vdd{kept} 0", f"V{lost.upper()}S 0 vdd{lost} 0"]
    if level == "toggle":
        # Explicit breakpoints every 100 ps on each 1 ns ramp, with an
        # adaptive step during the half-microsecond plateaus.
        edges = []
        for edge in range(2 * end + 1):
            edges.append(" ".join(f"{500 * edge + k / 10:g}n {0.132 * (10 - k if edge % 2 else k):g}"
                                  for k in range(11)))
        source = "VIN in 0 pwl(" + "\n+ ".join(edges) + ")"
    else:
        source = f"VIN in 0 dc {'0' if level == 'lo' else '1.32'}"
    lines += ["VGND vss 0 dc 0", source, "VCL out cl 0", "CCL cl 0 1.0n"]
    checks = {k: dict(v) for k, v in SEQ_CHECKS_ABS.items()
              if not k.startswith(("i_h_", "t_h_") if lost == "l" else ("i_l_", "t_l_"))}
    if level != "toggle":
        # With no IN edge the sustained limit applies throughout the ramp.
        for name in ("i_in_pk", f"i_{lost}_pk"):
            checks[name] = {"max": 5e-6, "description": "IN.2 (proposed) sustained throughout held-input run"}
        for name in ("t_in_over", f"t_{lost}_over"):
            checks[name] = {"max": 0, "description": "IN.2 (proposed) no time above 5 uA without an IN edge"}
    signed = [f"signed_{n}_{tag}_{m}" for n in ("in", lost) for tag in ("on", "off") for m in ("min", "max")]
    if rate == "ms":
        lines += monitors()
        analysis, options = f"tran 0.25u {end}m 0 {RAMP_MAX_STEP}", RAMP_OPTIONS
    else:
        analysis, options = f"tran 0.1n {end}.01u 0 1n", CURRENT_OPTIONS
    return transient(slug, lines, desc, "absent", analysis, [*checks, *signed], checks, options)


#: Matching threshold ramp of each rail and IN swing (spec section 3).
MATCHING_RAMP = {("vddh", "full"): "uvh_hi", ("vddh", "lim"): "uvh_lo",
                 ("vddl", "full"): "uvl_track", ("vddl", "lim"): "uvl_07"}


def thresholds(ramps: dict[str, dict]) -> dict:
    """Measured (rising, falling) thresholds per rail, swing and point, from the
    newest record of each ramp bench. None until every ramp of the current
    netlist has a complete record."""
    found = {}
    for key, slug in MATCHING_RAMP.items():
        records = sorted((SIM_DIR / slug / "records").glob("*.md"))
        if not records:
            return {}
        bundle = SIM_DIR / slug / "corners" / records[-1].stem
        if (bundle / "frozen" / f"{slug}.spice").read_text() != ramps[slug]["spice"]:
            return {}
        points = json.loads((bundle / "points.json").read_text())
        if any(p["status"] != "ok" for p in points):
            return {}
        found[key] = {p["corner_id"]: threshold_pair(p["measurements"]) for p in points}
    return found


def threshold_pair(measurements):
    """Rounded to 0.1 mV, so that every host that repeats the ramp gets the same
    value. The error is at most 50 ns on a 1 V/ms ramp."""
    return round(measurements["v_hr"], 4), round(measurements["v_hf"], 4)


SEQUENCE_CHECKS = {
    "vout_uv": {"max": 0.20, "description": "UVL.8 (proposed) OUT <= 0.20 V while either rail is undervoltage, outside the 500 ns assertion window"},
    "t_assert": {"max": 500e-9, "description": "UVL.10 (proposed) OUT <= 0.20 V within 500 ns of the first falling threshold"},
    "t_follow": {"max": 10e-6, "description": "UVL.11 (proposed) OUT follows IN within 10 us of both rails reaching their supply values"},
    "v_hi_gap": {"min": -0.05, "description": "UVL.7 (proposed) high level after release >= VDDH - 50 mV"},
    "v_lo": {"max": 0.05, "description": "UVL.7 (proposed) low level after release <= 50 mV"},
}
SEQUENCE_LEVELS = {  # slug tag -> (swing, IN / VDDL low, high); equal = held
    "lo": ("full", 0, 0), "lo3": ("lim", 0.3, 0.3), "hi7": ("lim", 0.7, 0.7), "hi": ("full", 1, 1),
    "tog": ("full", 0, 1), "tog37": ("lim", 0.3, 0.7),
}


#: The ramp settings stop ngspice at an IN or rail corner with the other rail at 0 V.
#: These are the inductive switching settings, with the same DC load on each replica.
SEQUENCE_OPTIONS = ("method=gear", "reltol=1e-4", "chgtol=1e-14")


def sequence(order: str, rate: str, level: str, measured: dict) -> dict:
    """Startup and shutdown in one rail order (spec section 3 matrix). The second
    rail starts 100 us after the first reaches its supply value, or zero."""
    slug = f"pwr_{order}_{rate}_{level}"
    swing, low, high = SEQUENCE_LEVELS[level]
    unit, slope = {"us": ("u", 1), "ms": ("u", 1000)}[rate]
    dwell, tail = (20, 10) if rate == "us" else (50, 100)
    first = {"hfirst": "VDDH rises and falls first", "lfirst": "VDDL rises and falls first",
             "both": "both rails together"}[order]
    desc = (f"Startup and shutdown at 1 V/{rate}, {first}, IN = "
            + (f"{low:g} VDDL(t)" if low == high else f"{low:g} <-> {high:g} VDDL(t) at 1 MHz") + ", 1.0 nF load.")
    rails = {"h": "vdd_val", "l": "vddl_val"}
    ramp_t = {k: f"{slope}*{v}" for k, v in rails.items()}
    if order == "both":
        up = {"h": "0", "l": "0"}
        ready = ramp_t["h"]
        down = {"h": f"{ready}+{dwell}", "l": f"{ready}+{dwell}"}
        stop = 2 * slope * 3.15 + dwell + tail
    else:
        lead, lag = ("h", "l") if order == "hfirst" else ("l", "h")
        up = {lead: "0", lag: f"{ramp_t[lead]}+100"}
        ready = f"{ramp_t[lead]}+100+{ramp_t[lag]}"
        down = {lead: f"{ready}+{dwell}", lag: f"{ready}+{dwell}+{ramp_t[lead]}+100"}
        stop = 2 * slope * (3.15 + 1.32) + 200 + dwell + tail
    lines = [f"* {slug}: {desc}", dut_block()]
    for k, top in rails.items():
        start = "" if up[k] == "0" else f"'({up[k]})*1{unit}' 0 "
        lines.append(f"V{k.upper()} vdd{k} 0 pwl(0 0 {start}'({up[k]}+{ramp_t[k]})*1{unit}' '{top}' "
                     f"'({down[k]})*1{unit}' '{top}' '({down[k]}+{ramp_t[k]})*1{unit}' 0)")
    lines.append("VGND vss 0 dc 0")
    if low == high:
        lines.append(f"BIN in 0 v={low}*v(vddl)")
    else:
        lines += [f"VTOG tog 0 pulse({low} {high} 0 1n 1n 499n 1u)", "BIN in 0 v=v(tog)*v(vddl)"]
    lines += ["VCL out cl 0", "CCL cl 0 1.0n",
              *(f"V{name.upper()} {name} 0 dc '{name}_val'" for name in ("vhr", "vhf", "vlr", "vlf")),
              *monitors(load=True, nodes=None if low == high else ("pg", "ngf", "out"))]
    checks = {k: v for k, v in SEQUENCE_CHECKS.items()
              if not (k == "v_hi_gap" and high < 0.5) and not (k == "v_lo" and low > 0.5)}
    values = {f"v{rail[-1]}{edge}_val": {cid: pair[i] for cid, pair in measured[rail, swing].items()}
              for rail in ("vddh", "vddl") for i, edge in enumerate("rf")}
    step = RAMP_MAX_STEP if rate == "ms" else "20n"
    # At the default trtol the 2 us ceiling overstates stress peaks by about 0.16 V.
    options = (*SEQUENCE_OPTIONS, "trtol=1") if rate == "ms" else SEQUENCE_OPTIONS
    return transient(slug, lines, desc, "sequence", f"tran 1n {stop:g}u 0 {step}", [*checks], checks,
                     options, values)


def assertion(rail: str, swing: str, measured: dict) -> dict:
    """UVL.10 stimulus: after release, one rail falls at 1 V/us from its supply
    value to 0.3 V below the falling threshold of its matching ramp."""
    slug = f"step_{rail}_{'hi' if swing == 'full' else '07'}"
    level = "VDDL" if swing == "full" else "0.7 VDDL"
    desc = f"{rail.upper()} falls at 1 V/us to 0.3 V below its measured threshold, IN = {level}, 1.0 nF load."
    top = {"vddh": "vdd_val", "vddl": "vddl_val"}
    # Rails rise together at 1 V/us, dwell to 20 us, then one falls. The scorer
    # takes the rail with the larger swing, so VDDH is constant while VDDL steps.
    wave = {r: f"pwl(0 0 '{v}*1u' '{v}'" for r, v in top.items()}
    wave[rail] += f" 20u '{top[rail]}' '20u+({top[rail]}-(thr_val-0.3))*1u' 'thr_val-0.3'"
    if rail == "vddl":
        wave["vddh"] = "pwl(0 'vdd_val'"
    lines = [f"* {slug}: {desc}", dut_block(), f"VH vddh 0 {wave['vddh']})", f"VL vddl 0 {wave['vddl']})",
             "VGND vss 0 dc 0", f"BIN in 0 v={'1' if swing == 'full' else '0.7'}*v(vddl)",
             "VCL out cl 0", "CCL cl 0 1.0n", "VTHR thr 0 dc 'thr_val'", *monitors(load=True)]
    checks = {
        "out_before_gap": {"min": -0.05, "description": "precondition: OUT high before the step"},
        "t_assert": {"max": 500e-9, "description": "UVL.10 (proposed) OUT <= 0.20 V within 500 ns of the falling threshold"},
        "vout_post": {"max": 0.20, "description": "UVL.8 (proposed) OUT <= 0.20 V after the assertion window"},
    }
    return transient(slug, lines, desc, "step", "tran 1n 25u 0 5n", [*checks, "v_end_margin"], checks,
                     SEQUENCE_OPTIONS, {"thr_val": {cid: pair[1] for cid, pair in measured[rail, swing].items()}})


#: UVL.9 rail states (VDDH, VDDL); each undervoltage rail is approached from below.
HOLD_STATES = (("1.8", "0"), ("1.8", "0.65"), ("vdd_val", "0"), ("vdd_val", "0.65"),
               ("1.8", "vddl_val"), ("2.15", "vddl_val"))


def hold() -> dict:
    slug = "hold_5ma"
    desc = "5 mA forced into OUT in six undervoltage rail states, IN low then high in each."
    h, l, force = ["0 0", "2u '1.8'"], ["0 0"], "pwl(0 0 2.5u 0 3u 5m)"
    vin = ["0 0"]
    for k, (vddh, vddl) in enumerate(HOLD_STATES):
        at = 4 + 20 * k
        if k:
            # VDDL drops out first and VDDH settles before VDDL returns.
            before = HOLD_STATES[k - 1]
            h += [f"{at}u '{before[0]}'", f"{at + 1}u '{vddh}'"]
            l += [f"{at}u '{before[1]}'"] + ([f"{at + 2}u '{before[1]}'", f"{at + 3}u '{vddl}'"])
        top = "1.32" if vddl == "0" else vddl
        vin += [f"{at + 10}u 0", f"{at + 10.001:.3f}u '{top}'", f"{at + 19.9:.1f}u '{top}'", f"{at + 19.901:.3f}u 0"]
    lines = [f"* {slug}: {desc}", dut_block(), "VH vddh 0 pwl(" + " ".join(h) + ")",
             "VL vddl 0 pwl(" + " ".join(l) + ")", "VGND vss 0 dc 0", "VIN in 0 pwl(" + "\n+ ".join(vin) + ")",
             f"IFRC 0 out {force}", "VCL out cl 0", "CCL cl 0 1.0n", *monitors(load=True)]
    names = [f"v_hold_{k + 1}_{t}" for k in range(len(HOLD_STATES)) for t in ("lo", "hi")]
    checks = {n: {"max": 0.20, "description": "UVL.9 (proposed) OUT <= 0.20 V with 5 mA forced in, VDDH/VDDL = "
                  + "/".join(HOLD_STATES[int(n[7]) - 1])} for n in names}
    return transient(slug, lines, desc, "hold", "tran 1n 124u 0 20n", names, checks, SEQUENCE_OPTIONS)


def benches(measured: dict | None = None) -> list[dict]:
    """Every bench; those that need measured thresholds only once the ramps of
    the current netlist are recorded (run those first, then render again).
    ``measured`` supplies thresholds that are not recorded yet."""
    out = []
    for tag, low, high in (("full", "0", "vddl_val"), ("lim", "0.3*vddl_val", "0.7*vddl_val")):
        for ltag, leads in LEADS.items():
            out.append(switching(f"sw_{tag}_{ltag}", low, high, leads))
    out.append(iq())
    ramps = [
        ramp("uvh_hi", "VDDH", "v=v(vddl)", "VDDL (sustained high)"),
        ramp("uvh_lo", "VDDH", "v=0.7*v(vddl)", "0.7 VDDL (logic-limit high)"),
        ramp("uvl_track", "VDDL", "v=v(vddl)", "VDDL(t)", "low"),
        ramp("uvl_07", "VDDL", "v=0.7*v(vddl)", "0.7 VDDL(t)", "low"),
        ramp("uvl_track_on", "VDDL", "v=v(vddl)", "VDDL(t)", "high"),
        ramp("uvl_07_on", "VDDL", "v=0.7*v(vddl)", "0.7 VDDL(t)", "high"),
    ]
    out += ramps
    out += [rail_absent("seq_vddl_absent_toggle", "VDDL", "toggle", "us"),
            rail_absent("seq_vddl_absent_hi", "VDDL", "hi", "us"),
            rail_absent("seq_vddl_absent_lo", "VDDL", "lo", "us"),
            rail_absent("seq_vddh_absent_toggle", "VDDH", "toggle", "us"),
            rail_absent("seq_vddh_absent_lo", "VDDH", "lo", "us"),
            rail_absent("seq_vddl_absent_hi_ms", "VDDL", "hi", "ms"),
            rail_absent("seq_vddl_absent_lo_ms", "VDDL", "lo", "ms"),
            rail_absent("seq_vddh_absent_lo_ms", "VDDH", "lo", "ms"),
            hold()]
    measured = measured or thresholds({b["slug"]: b for b in ramps})
    if measured:
        out += [assertion(rail, swing, measured) for rail in ("vddh", "vddl") for swing in ("full", "lim")]
        out += [sequence(order, rate, level, measured) for order in ("hfirst", "lfirst", "both")
                for rate, levels in (("ms", ("lo", "lo3", "hi7", "hi")), ("us", tuple(SEQUENCE_LEVELS)))
                for level in levels]
    return out


def render(manifest: dict) -> str:
    return json.dumps(manifest, indent=2) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true", help="verify the committed benches, write nothing")
    args = parser.parse_args(argv)
    drift = 0
    built = benches()
    if not any(b["slug"].startswith("pwr_") for b in built):
        print("threshold ramps of this netlist are not recorded: step_* and pwr_* not rendered", file=sys.stderr)
        drift = args.check
    for bench in built:
        tdir = SIM_DIR / bench["slug"] / "testbench"
        files = {
            tdir / f"{bench['slug']}.spice": bench["spice"],
            tdir / "tb.json": render(bench["tb"]),
        }
        for path, text in files.items():
            if args.check:
                if not path.is_file() or path.read_text() != text:
                    print(f"drifted: {path}", file=sys.stderr)
                    drift += 1
                continue
            path.parent.mkdir(parents=True, exist_ok=True)
            if not path.is_file() or path.read_text() != text:
                path.write_text(text)
                print(f"wrote {path.relative_to(REPO_ROOT)}")
    return 1 if drift else 0


if __name__ == "__main__":
    sys.exit(main())
