"""Solver cross-checks for switching and absent-rail currents."""

from __future__ import annotations

import dataclasses

# Include the previous extrema, both sides of the OUT threshold and the
# earlier timeout. Only the 0 nH benches grade ST.1 and ST.2.
_DIRECT = ("ff_-40c_3.15v", "sf_-40c_3.15v", "ff_125c_3.15v", "ss_-40c_3.15v",
           "ss_125c_2.85v")
_RING = ("fs_125c_3.15v", "ff_-40c_3.15v", "ss_-40c_3.15v", "ff_125c_3.15v",
         "fs_-40c_3.15v", "fs_27c_3.15v", "ff_-40c_3.00v", "ss_125c_3.15v", "sf_27c_3.15v")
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
    for step in (("1n", "500p", "250p") if ringing else ("1n", "500p")):
        for method in ("gear", "trap"):
            options = [f"method={method}", *tb.options[1:]]
            if step == "250p":
                # Separate the step-size check from the aggressive 500 ps
                # charge tolerances that sometimes stop at an input edge.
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
