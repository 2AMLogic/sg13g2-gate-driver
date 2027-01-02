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


def supplies(inductance: str, decoupling: bool) -> list[str]:
    """Supply and return inductors. The switching load adds the OUT lead."""
    if inductance == "0":
        return [
            "VH vddh_b 0 dc 'vdd_val'",
            "VL vddl 0 dc 'vddl_val'",
            "VGND vss_b 0 dc 0",
            "VH0 vddh vddh_b 0",
            "VG0 vss vss_b 0",
        ]
    return [
        "VH vddh_b 0 dc 'vdd_val'",
        "VL vddl 0 dc 'vddl_val'",
        "VGND vss_b 0 dc 0",
        f"LH vddh_b vddh_l {inductance}",
        f"LG vss_b vss_l {inductance}",
        "RHP vddh_l vddh_r 0.02",
        "RGP vss_l vss_r 0.02",
        "VH0 vddh vddh_r 0",
        "VG0 vss vss_r 0",
    ] + ([
        "LESL vddh_b cb 1n",
        "CBOARD cb vss_b 100n",
    ] if decoupling else [])


def transient(slug, lines, description, profile, analysis, measurements, checks, options=()):
    """One solver trace for both the functional rows and every stress screen."""
    return {
        "slug": slug, "spice": "\n".join(lines) + "\n",
        "tb": {
            "name": slug, "netlist": f"{slug}.spice", "description": description,
            "claim": "Evaluate the proposed functional limits and section 5 stress at P45.",
            "nominal_supply_v": NOMINAL_VDDH, "supply_tolerance": VDDH_TOL,
            "temperatures_c": [-40, 27, 125], "corners": ["mos"],
            "params": {"vddl_val": VDDL_OF_VDDH}, "analyses": [analysis],
            **({"options": list(options)} if options else {}),
            "measure": {name: "@trace" for name in measurements}, "checks": checks,
            "soa": {"bounds": SOA_BOUNDS, "profile": profile},
            "evidence": {"record_kind": "corner-matrix", "data_provenance":
                         "ngspice transient, solver samples from startup. PSP103 SWSOA=0. "
                         "RUH0/RUHK/RUH1/RUH2 ideal, no resistor variation."},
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


def switching(slug: str, low: str, high: str, inductance: str) -> dict:
    desc = f"Switching, IN {low} <-> {high}, {inductance} in OUT/VDDH/GND paths, 1.0 nF."
    lines = [
        f"* {slug}: {desc}",
        "* Third cycle at 1 MHz, 50 % duty, 1 ns edges.",
        dut_block(),
        *supplies(inductance, decoupling=True),
        f"VIN in 0 pulse('{low}' '{high}' 0 1n 1n 499n 1u)",
        *(["VCL out cl 0"] if inductance == "0" else
          [f"LOUT out load {inductance}", "VCL load cl 0"]),
        "CCL cl 0 1.0n",
    ]
    # Ringing currents and charge are diagnostic only (section 4).
    checks = {k: v for k, v in SW_CHECKS.items()
              if inductance == "0" or not k.startswith(("i_", "q_"))}
    pins = [f"{pin}_{extreme}" for pin in ("vddh", "vddl", "in") for extreme in ("min", "max")]
    if inductance != "0":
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
        *supplies("0", decoupling=False),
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
RAMP_MONITORS = ("a", "b", "pg", "ngf", "out", "u", "uvok", "ulh", "uhqb", "ulq",
                 "ulqb", "uhq", "inb", "in2", "ng", "pgb")


def ramp(slug: str, rail: str, in_src: str, in_desc: str, shifter: str = "") -> dict:
    """``shifter`` presets the latch a/b that VDDL = 0 leaves undriven. Without
    it the operating point lands on the unstable a = b balance and solver
    round-off picks the state."""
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
    preset = {"": [], "low": [".ic v(a)='vdd_val' v(b)=0"], "high": [".ic v(a)=0 v(b)='vdd_val'"]}[shifter]
    lines = [
        f"* {slug}: {desc}", dut_block(), *preset,
        "VH vddh 0 " + (pulse if high else "dc 'vdd_val'"),
        "VL vddl 0 " + ("dc 'vddl_val'" if high else pulse),
        "VGND vss 0 dc 0", f"BIN in 0 {in_src}", "VCL out cl 0", "CCL cl 0 1.0n",
    ]
    # Make fast internal transitions visible to ngspice's capacitor truncation
    # error control. Unity-gain voltage sources isolate these probes completely
    # from the DUT. The global step ceiling applies on quiet stretches only.
    for node in RAMP_MONITORS:
        lines.extend([f"E{node} rep_{node} 0 {node} 0 1", f"C{node} rep_{node} 0 10p"])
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
    "i_in_dc_on": {"max": 5e-6, "description": "IN.2 (proposed) settled current into or out of IN, present rail at its supply value, <= 5 uA"},
    "i_in_dc_off": {"max": 5e-6, "description": "IN.2 (proposed) settled current into or out of IN, present rail at 0 V, <= 5 uA"},
    "i_l_dc_on": {"max": 5e-6, "description": "IN.2 (proposed) settled current into the absent VDDL source, VDDH at its supply value, <= 5 uA"},
    "i_h_dc_on": {"max": 5e-6, "description": "IN.2 (proposed) settled current into the absent VDDH source, VDDL at its supply value, <= 5 uA"},
}


def rail_absent(slug: str, absent: str, in_desc: str, in_card: str) -> dict:
    """Rail-absent sequencing (spec section 3): one rail cycles at 1 V/us while the
    other is held at 0 V; OUT must stay low and nothing may backfeed."""
    lines = [f"* {slug}: {absent} held at 0 V while the other rail cycles 0 -> supply value -> 0 at 1 V/us;",
             f"* IN = {in_desc}. Rail-absent conditions of spec section 3 (IN.2 backfeed, UVL.8).", dut_block()]
    if absent == "VDDL":
        lines += ["VH vddh_b 0 pwl(0 0 'vdd_val*1u' 'vdd_val' 5u 'vdd_val' '(5+vdd_val)*1u' 0 10u 0)", "VH0 vddh vddh_b 0",
                  "VL vddl 0 dc 0"]
        lv, hv = "vl", "vh0"
        on, off, stop = "from=4.6u to=4.9u", "from=9.6u to=9.9u", "10.01u"
    else:
        lines += ["VH vddh 0 dc 0", "VL vddl_b 0 pwl(0 0 'vddl_val*1u' 'vddl_val' 3u 'vddl_val' '(3+vddl_val)*1u' 0 6u 0)",
                  "VL0 vddl vddl_b 0"]
        lv, hv = "vl0", "vh"
        on, off, stop = "from=2.6u to=2.9u", "from=5.6u to=5.9u", "6.01u"
    if in_card == "toggle":
        # Explicit breakpoints every 100 ps on each 1 ns ramp, with an
        # adaptive step during the half-microsecond plateaus.
        edges = []
        for edge in range(21 if absent == "VDDL" else 13):
            edges.append(" ".join(f"{500 * edge + k / 10:g}n {0.132 * (10 - k if edge % 2 else k):g}"
                                  for k in range(11)))
        in_card = "VIN in 0 pwl(" + "\n+ ".join(edges) + ")"
    lines += ["VGND vss 0 dc 0", in_card, "VCL out cl 0", "CCL cl 0 1.0n"]
    analyses = [
        f"tran 0.1n {stop} 0 1n",
        # Take magnitudes sample by sample after convergence. Behavioral
        # voltage sources solving abs(I) can themselves ring through zero.
        "let mag_in = abs(i(vin))", f"let mag_l = abs(i({lv}))", f"let mag_h = abs(i({hv}))",
        "meas tran out_max max v(out) from=0 to=" + stop.replace(".01u", "u"),
        "meas tran i_in_pk max mag_in from=0 to=" + stop.replace(".01u", "u"),
        "meas tran i_l_pk max mag_l from=0 to=" + stop.replace(".01u", "u"),
        "meas tran i_h_pk max mag_h from=0 to=" + stop.replace(".01u", "u"),
        f"meas tran i_in_dc_on avg mag_in {on}", f"meas tran i_in_dc_off avg mag_in {off}",
        f"meas tran i_l_dc_on avg mag_l {on}", f"meas tran i_h_dc_on avg mag_h {on}",
    ]
    checks = {k: v for k, v in SEQ_CHECKS_ABS.items()
              if (not k.startswith("i_l_") or absent == "VDDL")
              and (not k.startswith("i_h_") or absent == "VDDH")}
    if in_card.startswith("VIN in 0 dc"):
        for name in ("i_in_pk", "i_l_pk" if absent == "VDDL" else "i_h_pk"):
            checks[name] = {"max": 5e-6, "description": "IN.2 (proposed) sustained throughout held-input run"}
    bench = {
        "slug": slug, "spice": "\n".join(lines) + "\n",
        "tb": {
            "name": slug, "netlist": f"{slug}.spice",
            "description": f"{absent} absent while the other rail cycles at 1 V/us; IN = {in_desc}.",
            "claim": "UVL.8 and partial IN.2, peak and settled currents only.",
            "nominal_supply_v": NOMINAL_VDDH, "supply_tolerance": VDDH_TOL,
            "temperatures_c": [-40, 27, 125], "corners": ["mos"], "params": {"vddl_val": VDDL_OF_VDDH},
            "analyses": analyses, "options": list(CURRENT_OPTIONS),
            "measure": {k: k for k in SEQ_CHECKS_ABS},
            "checks": checks,
            "evidence": {"record_kind": "corner-matrix",
                         "data_provenance": "ngspice transient, 1 V/us rail cycle, .meas peaks and settled means"},
        },
    }
    signed_range(bench["tb"], "in_on", "vin", on)
    signed_range(bench["tb"], "in_off", "vin", off)
    signed_range(bench["tb"], "absent", "vl" if absent == "VDDL" else "vh", on)
    return bench


def benches() -> list[dict]:
    full, limit = "0", "vddl_val"
    out = []
    for tag, low, high in (("full", full, limit), ("lim", "0.3*vddl_val", "0.7*vddl_val")):
        for ltag, ind in (("l0", "0"), ("l2", "2n")):
            out.append(switching(f"sw_{tag}_{ltag}", low, high, ind))
    out.append(iq())
    out.append(ramp("uvh_hi", "VDDH", "v=v(vddl)", "VDDL (sustained high)"))
    out.append(ramp("uvh_lo", "VDDH", "v=0.7*v(vddl)", "0.7 VDDL (logic-limit high)"))
    out.append(ramp("uvl_track", "VDDL", "v=v(vddl)", "VDDL(t)", "low"))
    out.append(ramp("uvl_07", "VDDL", "v=0.7*v(vddl)", "0.7 VDDL(t)", "low"))
    out.append(ramp("uvl_track_on", "VDDL", "v=v(vddl)", "VDDL(t)", "high"))
    out.append(ramp("uvl_07_on", "VDDL", "v=0.7*v(vddl)", "0.7 VDDL(t)", "high"))
    out.append(rail_absent("seq_vddl_absent_toggle", "VDDL", "0 <-> 1.32 V at 1 MHz, 1 ns edges",
                           "toggle"))
    out.append(rail_absent("seq_vddl_absent_hi", "VDDL", "1.32 V held", "VIN in 0 dc 1.32"))
    out.append(rail_absent("seq_vddh_absent_toggle", "VDDH", "0 <-> 1.32 V at 1 MHz, 1 ns edges",
                           "toggle"))
    return out


def render(manifest: dict) -> str:
    return json.dumps(manifest, indent=2) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true", help="verify the committed benches, write nothing")
    args = parser.parse_args(argv)
    drift = 0
    for bench in benches():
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
