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
import re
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

# ngspice thresholds the PSP103 cards warn above (spec section 5): HV 3.0 V,
# LV 1.6 V on gate and drain pairs, 1.6 V on body pairs.
SOA_BOUNDS = {
    "sg13_hv_nmos": {
        "vgs": {"max_v": 3.3, "basis": "SOA.1 (ratified): sg13_hv NMOS VGS 0..+3.30 V, L >= 0.6 um"},
        "vgd": {"max_v": 3.3, "basis": "SOA.3 (proposed): |VGD| <= 3.30 V, same oxide as VGS"},
        "vgb": {"max_v": 3.3, "basis": "SOA.3 (proposed): |VGB| <= 3.30 V, same oxide as VGS"},
        "vds": {"max_v": 3.3, "basis": "SOA.4/SOA.5 (proposed working limit): |VDS| <= 3.30 V"},
        "vbs": {"max_v": 3.3, "basis": "SOA.6 (proposed screen): |VBS| <= 3.30 V reverse"},
        "vbd": {"max_v": 3.3, "basis": "SOA.6 (proposed screen): |VBD| <= 3.30 V reverse"},
    },
    "sg13_hv_pmos": {
        "vgs": {"max_v": 3.3, "basis": "SOA.1 (ratified): sg13_hv PMOS VGS -3.30..0 V, L >= 0.5 um"},
        "vgd": {"max_v": 3.3, "basis": "SOA.3 (proposed): |VGD| <= 3.30 V, same oxide as VGS"},
        "vgb": {"max_v": 3.3, "basis": "SOA.3 (proposed): |VGB| <= 3.30 V, same oxide as VGS"},
        "vds": {"max_v": 3.3, "basis": "SOA.4/SOA.5 (proposed working limit): |VDS| <= 3.30 V"},
        "vbs": {"max_v": 3.3, "basis": "SOA.6 (proposed screen): |VBS| <= 3.30 V reverse"},
        "vbd": {"max_v": 3.3, "basis": "SOA.6 (proposed screen): |VBD| <= 3.30 V reverse"},
    },
    "sg13_lv_nmos": {
        "vgs": {"max_v": 1.65, "basis": "SOA.1 (ratified): sg13_lv NMOS VGS 0..+1.65 V"},
        "vgd": {"max_v": 1.65, "basis": "SOA.3 (proposed): |VGD| <= 1.65 V, same oxide as VGS"},
        "vgb": {"max_v": 1.65, "basis": "SOA.3 (proposed): |VGB| <= 1.65 V, same oxide as VGS"},
        "vds": {"max_v": 1.65, "basis": "SOA.4/SOA.5 (proposed working limit): |VDS| <= 1.65 V"},
        "vbs": {"max_v": 1.65, "basis": "SOA.6 (proposed screen): |VBS| <= 1.65 V reverse"},
        "vbd": {"max_v": 1.65, "basis": "SOA.6 (proposed screen): |VBD| <= 1.65 V reverse"},
    },
    "sg13_lv_pmos": {
        "vgs": {"max_v": 1.65, "basis": "SOA.1 (ratified): sg13_lv PMOS VGS -1.65..0 V"},
        "vgd": {"max_v": 1.65, "basis": "SOA.3 (proposed): |VGD| <= 1.65 V, same oxide as VGS"},
        "vgb": {"max_v": 1.65, "basis": "SOA.3 (proposed): |VGB| <= 1.65 V, same oxide as VGS"},
        "vds": {"max_v": 1.65, "basis": "SOA.4/SOA.5 (proposed working limit): |VDS| <= 1.65 V"},
        "vbs": {"max_v": 1.65, "basis": "SOA.6 (proposed screen): |VBS| <= 1.65 V reverse"},
        "vbd": {"max_v": 1.65, "basis": "SOA.6 (proposed screen): |VBD| <= 1.65 V reverse"},
    },
}

#: Proposed spec limits (spec section 4) the switching benches grade in
#: ngspice so every point carries its own verdict.
SW_CHECKS = {
    "t_pd_r": {"max": 20e-9, "description": "TIM.1 (proposed) rising propagation delay <= 20 ns"},
    "t_pd_f": {"max": 20e-9, "description": "TIM.1 (proposed) falling propagation delay <= 20 ns"},
    "t_rise": {"max": 18e-9, "description": "TIM.2 (proposed) 10-90 % rise <= 18 ns"},
    "t_fall": {"max": 18e-9, "description": "TIM.3 (proposed) 90-10 % fall <= 18 ns"},
    "v_hi_gap": {"min": -0.05, "description": "TIM.4 (proposed) high level >= VDDH - 50 mV"},
    "v_lo": {"max": 0.05, "description": "TIM.4 (proposed) low level <= 50 mV"},
    "dt_r": {"min": 0.5e-9, "max": 5e-9, "description": "DT.1 (proposed) dead-time 0.5..5 ns, rising IN edge"},
    "dt_f": {"min": 0.5e-9, "max": 5e-9, "description": "DT.1 (proposed) dead-time 0.5..5 ns, falling IN edge"},
    "q_st_r": {"max": 0.15e-9, "description": "ST.1 (proposed) shoot-through charge <= 0.15 nC, rising IN edge"},
    "q_st_f": {"max": 0.15e-9, "description": "ST.1 (proposed) shoot-through charge <= 0.15 nC, falling IN edge"},
    "i_st_r": {"max": 50e-3, "description": "ST.2 (proposed) shoot-through peak <= 50 mA, rising IN edge"},
    "i_st_f": {"max": 50e-3, "description": "ST.2 (proposed) shoot-through peak <= 50 mA, falling IN edge"},
    "out_min": {"min": -0.15, "description": "section 1 (ratified) output excursion >= -0.15 V"},
    "out_max_gap": {"max": 0.15, "description": "section 1 (ratified) output excursion <= VDDH + 0.15 V"},
}

SW_MEASURES = {
    "t_pd_r": "t_out_r-t_in_r",
    "t_pd_f": "t_out_f-t_in_f",
    "t_rise": "t90_r-t10_r",
    "t_fall": "t10_f-t90_f",
    "v_hi_gap": "v_hi_gap",
    "v_lo": "v_lo",
    "i_src": "i_src",
    "i_sink": "-i_sink",
    "dt_r": "t_pg_on_r-t_ng_off_r",
    "dt_f": "t_ng_on_f-t_pg_off_f",
    "q_st_r": "q_st_r",
    "q_st_f": "q_st_f",
    "i_st_r": "i_st_r",
    "i_st_f": "i_st_f",
    "out_min": "out_min",
    "out_max_gap": "out_max_gap",
}

#: Measurements on the third cycle (spec section 2): IN rises at 2.0 us and
#: falls at 2.5 us; the shoot-through windows run to the next opposite
#: crossing, so the deck must reach 3.0 us.
SW_ANALYSES = [
    "tran 0.1n 3.01u 0 0.1n",
    "meas tran t_in_r when v(in)=v(mid) rise=3",
    "meas tran t_in_f when v(in)=v(mid) fall=3",
    "meas tran t_out_r when v(out)=v(midh) rise=3",
    "meas tran t_out_f when v(out)=v(midh) fall=3",
    "meas tran t10_r when v(out)=v(n10) rise=3",
    "meas tran t90_r when v(out)=v(n90) rise=3",
    "meas tran t90_f when v(out)=v(n90) fall=3",
    "meas tran t10_f when v(out)=v(n10) fall=3",
    "meas tran v_hi_gap find v(higap) at=2.49u",
    "meas tran v_lo find v(out) at=2.99u",
    "meas tran i_src max i(vcl) from=2.0u to=2.5u",
    "meas tran i_sink min i(vcl) from=2.5u to=3.0u",
    "meas tran t_ng_off_r when v(ngf)=v(ngt) fall=3",
    "meas tran t_pg_on_r when v(pg)=v(pgt) fall=3",
    "meas tran t_pg_off_f when v(pg)=v(pgt) rise=3",
    "meas tran t_ng_on_f when v(ngf)=v(ngt) rise=3",
    "meas tran q_st_r integ v(isn) from=2.0u to=2.5u",
    "meas tran i_st_r max v(isn) from=2.0u to=2.5u",
    "meas tran q_st_f integ v(isp) from=2.5u to=3.0u",
    "meas tran i_st_f max v(isp) from=2.5u to=3.0u",
    "meas tran out_min min v(out) from=1.9u to=3.0u",
    "meas tran out_max_gap max v(higap) from=1.9u to=3.0u",
]

#: SOA decks score one full switching cycle after start-up.
SW_SOA_ANALYSES = ["tran 0.1n 1.01u 0 0.1n", "meas tran v_hi find v(out) at=0.49u"]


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
    """Rail and return sources. ``inductance`` adds it to VDDH, VDDL-less logic
    return and OUT as the spec's ringing setup; ``decoupling`` adds the
    100 nF board capacitor with 1 nH ESL on VDDH."""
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


def probes(extra: list[str] = ()) -> list[str]:
    """Reference thresholds as nodes so .meas WHEN compares two vectors."""
    return [
        "Bmid mid 0 v=v(vddl)/2",
        "Bmidh midh 0 v=v(vddh)/2",
        "Bn10 n10 0 v=0.1*v(vddh)",
        "Bn90 n90 0 v=0.9*v(vddh)",
        "Bpgt pgt 0 v=v(vhp)-0.4",
        "Bngt ngt 0 v=v(vsn)+0.4",
        "Bisn isn 0 v=max(i(vsn),0)",
        "Bisp isp 0 v=max(i(vsp),0)",
        "Bhigap higap 0 v=v(out)-v(vddh)",
        *extra,
    ]


def switching(slug: str, low: str, high: str, inductance: str, soa: bool) -> dict:
    lines = [
        f"* {slug}: switching bench, IN {low} <-> {high}, series inductance {inductance} in OUT/VDDH/GND.",
        "* Measures TIM.1-4, DRV.1-2, DT.1, ST.1-2 and the section-1 output excursion",
        "* on the third cycle at 1 MHz, 50 % duty, 1 ns edges, 1.0 nF load, 100 ps max step.",
        dut_block(),
        *supplies(inductance, decoupling=True),
        f"VIN in 0 pulse('{low}' '{high}' 0 1n 1n 499n 1u)",
        "VCL out cl 0",
        f"CCL cl 0 {1.0}n",
        *probes(),
    ]
    return {
        "slug": slug,
        "spice": "\n".join(lines) + "\n",
        "tb": {
            "name": slug,
            "netlist": f"{slug}.spice",
            "description": f"Switching, IN {low} <-> {high}, {inductance} in OUT/VDDH/GND paths, 1.0 nF.",
            "claim": ("Proposed DRV.1-2, TIM.1-4, DT.1, ST.1-2 and the ratified section-1 output excursion "
                      "at every P45 point, measured on the third cycle."),
            "netlist_provenance": "schematic",
            "nominal_supply_v": NOMINAL_VDDH,
            "supply_tolerance": VDDH_TOL,
            "temperatures_c": [-40, 27, 125],
            "corners": ["mos"],
            "params": {"vddl_val": VDDL_OF_VDDH},
            "analyses": SW_SOA_ANALYSES if soa else SW_ANALYSES,
            "measure": SW_MEASURES if not soa else {"v_hi": "v_hi"},
            "checks": {} if soa else SW_CHECKS,
            **({"soa": {"bounds": SOA_BOUNDS}} if soa else {}),
            "evidence": {
                "record_kind": "characterization" if soa else "corner-matrix",
                "data_provenance": ("ngspice transient of the klt-netlisted schematic; stress scored at every "
                                    "solver sample over one switching cycle." if soa else
                                    "ngspice transient of the klt-netlisted schematic, .meas on the third cycle."),
                "extra": {"IN swing": f"{low} <-> {high}", "series inductance": inductance},
            },
        },
    }


IQ_ANALYSES = [
    "tran 10n 40.01u 0 10n",
    "meas tran iq_h_in0 avg i(vh0) from=19u to=20u",
    "meas tran iq_l_in0 avg i(vl) from=19u to=20u",
    "meas tran iq_h_in1 avg i(vh0) from=39u to=40u",
    "meas tran iq_l_in1 avg i(vl) from=39u to=40u",
    "meas tran v_out_open find v(out) at=39.9u",
]

IQ_CHECKS = {
    "iq_h_in0": {"max": 60e-6, "description": "IQ.1 (proposed) static VDDH current, IN = 0, <= 60 uA (graded at 27 C)"},
    "iq_h_in1": {"max": 60e-6, "description": "IQ.1 (proposed) static VDDH current, IN = VDDL, <= 60 uA (graded at 27 C)"},
    "iq_l_in0": {"max": 10e-6, "description": "IQ.2 (proposed) static VDDL current, IN = 0, <= 10 uA (graded at 27 C)"},
    "iq_l_in1": {"max": 10e-6, "description": "IQ.2 (proposed) static VDDL current, IN = VDDL, <= 10 uA (graded at 27 C)"},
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
    "t_assert": {"max": 500e-9, "description": "UVL.10 (proposed) assertion delay <= 500 ns"},
    "t_compl": {"max": 10e-6, "description": "UVL.1 release completion within 10 us"},
    "compl_min": {"min": 0.0, "description": "release completion: V(OUT) stays >= 0.5 VDDH until the falling ramp"},
    "vout_pre": {"max": 0.20, "description": "UVL.8 (proposed) OUT <= 0.20 V before release"},
    "vout_post": {"max": 0.20, "description": "UVL.8 (proposed) OUT <= 0.20 V after the assertion window"},
}
RAMP_CHECKS_L = {
    "v_hr": {"min": 0.85, "max": 1.00, "description": "UVL.4 (proposed) VDDL rising release 0.85..1.00 V"},
    "v_hf": {"min": 0.70, "max": 0.88, "description": "UVL.5 (proposed) VDDL falling assert 0.70..0.88 V"},
    "hyst": {"min": 0.12, "max": 0.25, "description": "UVL.6 (proposed) VDDL hysteresis 120..250 mV"},
    "t_assert": {"max": 500e-9, "description": "UVL.10 (proposed) assertion delay <= 500 ns"},
    "t_compl": {"max": 10e-6, "description": "UVL.4 release completion within 10 us"},
    "compl_min": {"min": 0.0, "description": "release completion: V(OUT) stays >= 0.5 VDDH until the falling ramp"},
    "vout_pre": {"max": 0.20, "description": "UVL.8 (proposed) OUT <= 0.20 V before release"},
    "vout_post": {"max": 0.20, "description": "UVL.8 (proposed) OUT <= 0.20 V after the assertion window"},
}


def ramp(slug: str, rail: str, in_src: str, in_desc: str, soa: bool) -> dict:
    """Threshold ramp (spec section 3): the swept rail 0 -> supply value -> 0 at
    1 V/ms with the other rail held; IN per ``in_src``."""
    lines = [
        f"* {slug}: {rail} threshold ramp at 1 V/ms (0 -> supply value -> 0), other rail at its",
        f"* supply value, IN = {in_desc}. UVL.1-6/8/10/11 definitions of spec section 3.",
        dut_block(),
    ]
    if rail == "VDDH":
        lines += [
            "VH vddh 0 pwl(0 0 3m 'vdd_val' 4m 'vdd_val' 7m 0 8m 0)",
            "VL vddl 0 dc 'vddl_val'",
            "VGND vss 0 dc 0",
            *(["VIN in 0 dc 0"] if in_src == "0" else [f"BIN in 0 {in_src}"]),
            "Bhcmp hcmp 0 v=v(out)-0.5*v(vddh)-1m",
            "Bhcmp2 hcmp2 0 v=v(out)-0.5*v(vddh)",
            "VCL out cl 0",
            "CCL cl 0 1.0n",
        ]
        analyses = [
            "tran 0.5u 8.01m 0 0.5u",
            "meas tran v_hr find v(vddh) when v(out)=0.2 rise=1",
            "meas tran t_hr when v(out)=0.2 rise=1",
            "meas tran t_hr50 when v(hcmp2)=0 rise=1",
            "meas tran compl_min min v(hcmp2) from=2.75m to=4m",
            "meas tran vout_pre max v(out) from=0 to=2.38m",
            "meas tran v_hf find v(vddh) when v(hcmp)=0 fall=1 from=3.01m",
            "meas tran t_hf when v(hcmp)=0 fall=1 from=3.01m",
            "meas tran t_lo200 when v(out)=0.2 fall=1 from=3.01m",
            "meas tran vout_post max v(out) from=4.7m to=8m",
        ]
        checks = RAMP_CHECKS_H
    else:
        lines += [
            "VH vddh 0 dc 'vdd_val'",
            "VL vddl 0 pwl(0 0 1.2m 'vddl_val' 2m 'vddl_val' 3.2m 0 4m 0)",
            "VGND vss 0 dc 0",
            *(["VIN in 0 dc 0"] if in_src == "0" else [f"BIN in 0 {in_src}"]),
            "Blcmp lcmp 0 v=v(out)-0.5*v(vddh)-1m",
            "Blcmp2 lcmp2 0 v=v(out)-0.5*v(vddh)",
            "VCL out cl 0",
            "CCL cl 0 1.0n",
        ]
        analyses = [
            "tran 0.5u 4.01m 0 0.5u",
            "meas tran v_hr find v(vddl) when v(out)=0.2 rise=1",
            "meas tran t_hr when v(out)=0.2 rise=1",
            "meas tran t_hr50 when v(lcmp2)=0 rise=1",
            "meas tran compl_min min v(lcmp2) from=1.05m to=2m",
            "meas tran vout_pre max v(out) from=0 to=0.78m",
            "meas tran v_hf find v(vddl) when v(lcmp)=0 fall=1 from=2.01m",
            "meas tran t_hf when v(lcmp)=0 fall=1 from=2.01m",
            "meas tran t_lo200 when v(out)=0.2 fall=1 from=2.01m",
            "meas tran vout_post max v(out) from=2.7m to=4m",
        ]
        checks = RAMP_CHECKS_L
    if soa:
        analyses = ["tran 0.25u 8.01m 0 0.25u" if rail == "VDDH" else "tran 0.25u 4.01m 0 0.25u",
                    "meas tran v_hi find v(out) at=3.9m" if rail == "VDDH" else "meas tran v_hi find v(out) at=1.9m"]
    measure = {k: k for k in checks} if not soa else {"v_hi": "v_hi"}
    if not soa:
        measure["hyst"] = "v_hr-v_hf"
        measure["t_assert"] = "t_lo200-t_hf"
        measure["t_compl"] = "t_hr50-t_hr"
    return {
        "slug": slug,
        "spice": "\n".join(lines) + "\n",
        "tb": {
            "name": slug, "netlist": f"{slug}.spice",
            "description": f"{rail} UVLO threshold ramp at 1 V/ms, IN = {in_desc}, 1.0 nF load.",
            "claim": (f"UVL thresholds, hysteresis, assertion delay, release completion and the 0.20 V clamp "
                      f"on a {rail} ramp with IN = {in_desc}."),
            "nominal_supply_v": NOMINAL_VDDH, "supply_tolerance": VDDH_TOL,
            "temperatures_c": [-40, 27, 125], "corners": ["mos"],
            "params": {"vddl_val": VDDL_OF_VDDH},
            "analyses": analyses, "measure": measure, "checks": {} if soa else checks,
            **({"soa": {"bounds": SOA_BOUNDS}} if soa else {}),
            "evidence": {"record_kind": "characterization" if soa else "corner-matrix",
                         "data_provenance": "ngspice transient of a 1 V/ms rail ramp, .meas per spec section 3"},
        },
    }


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
        lines += ["VH vddh_b 0 pwl(0 0 3u 'vdd_val' 5u 'vdd_val' 8u 0 10u 0)", "VH0 vddh vddh_b 0",
                  "VL vddl 0 dc 0",
                  "Biin iin 0 v=abs(i(vin))", "Bil il 0 v=abs(i(vl))", "Bih ih 0 v=abs(i(vh0))"]
        on, off, stop = "from=4.5u to=4.9u", "from=9.5u to=9.9u", "10.01u"
    else:
        lines += ["VH vddh 0 dc 0", "VL vddl_b 0 pwl(0 0 1.2u 'vddl_val' 3u 'vddl_val' 4.2u 0 6u 0)",
                  "VL0 vddl vddl_b 0",
                  "Biin iin 0 v=abs(i(vin))", "Bil il 0 v=abs(i(vl0))", "Bih ih 0 v=abs(i(vh))"]
        on, off, stop = "from=2.5u to=2.9u", "from=5.5u to=5.9u", "6.01u"
    lines += ["VGND vss 0 dc 0", in_card, "VCL out cl 0", "CCL cl 0 1.0n"]
    analyses = [
        f"tran 0.1n {stop} 0 0.1n",
        "meas tran out_max max v(out) from=0 to=" + stop.replace(".01u", "u"),
        "meas tran i_in_pk max v(iin) from=0 to=" + stop.replace(".01u", "u"),
        "meas tran i_l_pk max v(il) from=0 to=" + stop.replace(".01u", "u"),
        "meas tran i_h_pk max v(ih) from=0 to=" + stop.replace(".01u", "u"),
        f"meas tran i_in_dc_on avg v(iin) {on}", f"meas tran i_in_dc_off avg v(iin) {off}",
        f"meas tran i_l_dc_on avg v(il) {on}", f"meas tran i_h_dc_on avg v(ih) {on}",
    ]
    return {
        "slug": slug, "spice": "\n".join(lines) + "\n",
        "tb": {
            "name": slug, "netlist": f"{slug}.spice",
            "description": f"{absent} absent while the other rail cycles at 1 V/us; IN = {in_desc}.",
            "claim": "Rail-absent behavior of spec section 3: OUT stays low and no backfeed into IN or the absent rail.",
            "nominal_supply_v": NOMINAL_VDDH, "supply_tolerance": VDDH_TOL,
            "temperatures_c": [-40, 27, 125], "corners": ["mos"], "params": {"vddl_val": VDDL_OF_VDDH},
            "analyses": analyses, "measure": {k: k for k in SEQ_CHECKS_ABS},
            # only the absent rail's source current is a backfeed; the present rail
            # supplies the logic and is recorded, not graded
            "checks": {k: v for k, v in SEQ_CHECKS_ABS.items()
                       if (not k.startswith("i_l_") or absent == "VDDL")
                       and (not k.startswith("i_h_") or absent == "VDDH")},
            "evidence": {"record_kind": "corner-matrix",
                         "data_provenance": "ngspice transient, 1 V/us rail cycle, .meas peaks and settled means"},
        },
    }


def benches() -> list[dict]:
    full, limit = "0", "vddl_val"
    out = []
    for tag, low, high in (("full", full, limit), ("lim", "0.3*vddl_val", "0.7*vddl_val")):
        for ltag, ind in (("l0", "0"), ("l2", "2n")):
            out.append(switching(f"sw_{tag}_{ltag}", low, high, ind, soa=False))
            out.append(switching(f"sw_{tag}_{ltag}_soa", low, high, ind, soa=True))
    out.append(iq())
    out.append(ramp("uvh_hi", "VDDH", "v=v(vddl)", "VDDL (sustained high)", soa=False))
    out.append(ramp("uvh_hi_soa", "VDDH", "v=v(vddl)", "VDDL (sustained high)", soa=True))
    out.append(ramp("uvh_lo", "VDDH", "v=0.7*v(vddl)", "0.7 VDDL (logic-limit high)", soa=False))
    out.append(ramp("uvl_track", "VDDL", "v=v(vddl)", "VDDL(t)", soa=False))
    out.append(ramp("uvl_track_soa", "VDDL", "v=v(vddl)", "VDDL(t)", soa=True))
    out.append(ramp("uvl_07", "VDDL", "v=0.7*v(vddl)", "0.7 VDDL(t)", soa=False))
    out.append(rail_absent("seq_vddl_absent_toggle", "VDDL", "0 <-> 1.32 V at 1 MHz, 1 ns edges",
                           "VIN in 0 pulse(0 1.32 0 1n 1n 499n 1u)"))
    out.append(rail_absent("seq_vddl_absent_hi", "VDDL", "1.32 V held", "VIN in 0 dc 1.32"))
    out.append(rail_absent("seq_vddh_absent_toggle", "VDDH", "0 <-> 1.32 V at 1 MHz, 1 ns edges",
                           "VIN in 0 pulse(0 1.32 0 1n 1n 499n 1u)"))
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
