#!/usr/bin/env python3
"""One-shot placement helper that wrote ``design/gate_driver.sch``.

The ``.sch`` it produced is the source of truth: edit it in xschem (or
regenerate from the table here and re-run ``klt netlist``). Every device pin
gets its own net label, so the sheet is flat (one sheet, primitive devices
only) and ``klt netlist`` emits a flat SPICE netlist the sim harness can
score device by device (``sim/harness/soa.py`` reads flat fragments only).

Pin geometry comes from the PDK symbols (``sg13g2_pr``) and xschem's stock
``devices`` library; a symbol pin at ``(px, py)`` lands at ``(x + px, y - py)``
in schematic coordinates for orientation 0, and the netlist's pin order is
the symbol's pin order (D G S B), both verified against ``klt netlist``
output. Ports are
``iopin`` symbols at the end of a short wire stub off one device pin.
"""

from __future__ import annotations

import sys
from pathlib import Path

PINS = {  # symbol-space pin coordinates (drain, gate, source, body)
    "sg13_hv_nmos": ((20, -30), (-20, 0), (20, 30), (20, 0)),
    "sg13_lv_nmos": ((20, -30), (-20, 0), (20, 30), (20, 0)),
    "sg13_hv_pmos": ((20, 30), (-20, 0), (20, -30), (20, 0)),
    "sg13_lv_pmos": ((20, 30), (-20, 0), (20, -30), (20, 0)),
}

#: (name, model, (drain, gate, source, body), parameters)
MOS = [
    # input receiver (sg13_lv): two inverters, IN drives the first gate directly (1.32 V is
    # inside the 1.65 V oxide limit) so a 0.7 VDDL high keeps its full overdrive
    ("IIP1", "sg13_lv_pmos", ("inb", "in", "vddl", "vddl"), "w=5u l=0.13u ng=1 m=1"),
    ("IIN1", "sg13_lv_nmos", ("inb", "in", "vss", "vss"), "w=2u l=0.13u ng=1 m=1"),
    ("IIP2", "sg13_lv_pmos", ("in2", "inb", "vddl", "vddl"), "w=8u l=0.13u ng=1 m=1"),
    ("IIN2", "sg13_lv_nmos", ("in2", "inb", "vss", "vss"), "w=8u l=0.13u ng=1 m=1"),
    # level shifter (sg13_hv): cross-coupled pmos load, nmos pull-downs strong enough to flip
    # it below the VDDL release threshold, nmos keepers, and mos-capacitor loads (lsa/lsb)
    # that damp the capacitive kick through the pull-downs
    ("LSP1", "sg13_hv_pmos", ("a", "b", "vddh", "vddh"), "w=2.5u l=1.0u ng=1 m=1"),
    ("LSP2", "sg13_hv_pmos", ("b", "a", "vddh", "vddh"), "w=2.5u l=1.0u ng=1 m=1"),
    ("LSN1", "sg13_hv_nmos", ("a", "in2", "vss", "vss"), "w=28u l=0.6u ng=1 m=1"),
    ("LSN2", "sg13_hv_nmos", ("b", "inb", "vss", "vss"), "w=28u l=0.6u ng=1 m=1"),
    ("LSN3", "sg13_hv_nmos", ("a", "b", "vss", "vss"), "w=5u l=0.6u ng=1 m=1"),
    ("LSN4", "sg13_hv_nmos", ("b", "a", "vss", "vss"), "w=5u l=0.6u ng=1 m=1"),
    ("LSA", "sg13_hv_nmos", ("a", "a", "a", "vss"), "w=20u l=0.6u ng=1 m=1"),
    ("LSB", "sg13_hv_nmos", ("b", "b", "b", "vss"), "w=20u l=0.6u ng=1 m=1"),
    # undervoltage reset: u pulls b low, so the latch always leaves undervoltage in the
    # output-low state whatever VDDL = 0 left in it
    ("LSR", "sg13_hv_nmos", ("b", "u", "vss", "vss"), "w=4u l=0.6u ng=1 m=1"),
    # break-before-make: pgb = nor(a, ng), ng = nor(b, pgb); bbc1/bbc2 set the dead-time
    ("BBP1", "sg13_hv_pmos", ("pgbb", "a", "vddh", "vddh"), "w=2u l=0.6u ng=1 m=1"),
    ("BBP2", "sg13_hv_pmos", ("pgb", "ng", "pgbb", "vddh"), "w=2u l=0.6u ng=1 m=1"),
    ("BBN1", "sg13_hv_nmos", ("pgb", "a", "vss", "vss"), "w=2u l=0.6u ng=1 m=1"),
    ("BBN2", "sg13_hv_nmos", ("pgb", "ng", "vss", "vss"), "w=2u l=0.6u ng=1 m=1"),
    ("BBP3", "sg13_hv_pmos", ("ngbb", "b", "vddh", "vddh"), "w=2u l=0.6u ng=1 m=1"),
    ("BBP4", "sg13_hv_pmos", ("ng", "pgb", "ngbb", "vddh"), "w=2u l=0.6u ng=1 m=1"),
    ("BBN3", "sg13_hv_nmos", ("ng", "b", "vss", "vss"), "w=2u l=0.6u ng=1 m=1"),
    ("BBN4", "sg13_hv_nmos", ("ng", "pgb", "vss", "vss"), "w=2u l=0.6u ng=1 m=1"),
    ("BBC1", "sg13_hv_nmos", ("pgb", "pgb", "pgb", "vss"), "w=95u l=0.6u ng=1 m=1"),
    ("BBC2", "sg13_hv_nmos", ("ng", "ng", "ng", "vss"), "w=107u l=0.6u ng=1 m=1"),
    # pmos gate chain: pgb -> pg1 -> pg2 -> nand(pg2, uvok) -> pg. RPG in the pull-down sets
    # the turn-on slew of OPM, and with it di/dt in the VDDH lead
    ("PG1P", "sg13_hv_pmos", ("pg1", "pgb", "vddh", "vddh"), "w=6u l=0.5u ng=1 m=1"),
    ("PG1N", "sg13_hv_nmos", ("pg1", "pgb", "vss", "vss"), "w=3.0u l=0.6u ng=1 m=1"),
    ("PG2P", "sg13_hv_pmos", ("pg2", "pg1", "vddh", "vddh"), "w=20u l=0.5u ng=1 m=1"),
    ("PG2N", "sg13_hv_nmos", ("pg2", "pg1", "vss", "vss"), "w=10.0u l=0.6u ng=1 m=1"),
    ("PG3P", "sg13_hv_pmos", ("pg", "pg2", "vddh", "vddh"), "w=90u l=0.5u ng=1 m=1"),
    ("PG3Q", "sg13_hv_pmos", ("pg", "uvok", "vddh", "vddh"), "w=40u l=0.5u ng=1 m=1"),
    ("PG3N", "sg13_hv_nmos", ("pgu", "pg2", "pgd", "vss"), "w=40u l=0.6u ng=1 m=2"),
    ("PG3M", "sg13_hv_nmos", ("pgd", "uvok", "vss", "vss"), "w=40u l=0.6u ng=1 m=2"),
    ("OPM", "sg13_hv_pmos", ("outp", "pg", "vhp", "vddh"), "w=20u l=0.5u ng=1 m=120"),
    # nmos gate chain: ng -> ng1 -> ng2 -> ng3 -> nand(ng3, uvok) -> ngf. RNG in the pull-up
    # sets the turn-on slew of ONM, and with it the bounce on the GND lead
    ("NG1P", "sg13_hv_pmos", ("ng1", "ng", "vddh", "vddh"), "w=6u l=0.5u ng=1 m=1"),
    ("NG1N", "sg13_hv_nmos", ("ng1", "ng", "vss", "vss"), "w=3.0u l=0.6u ng=1 m=1"),
    ("NG2P", "sg13_hv_pmos", ("ng2", "ng1", "vddh", "vddh"), "w=12u l=0.5u ng=1 m=1"),
    ("NG2N", "sg13_hv_nmos", ("ng2", "ng1", "vss", "vss"), "w=6.0u l=0.6u ng=1 m=1"),
    ("NG3P", "sg13_hv_pmos", ("ng3", "ng2", "vddh", "vddh"), "w=24u l=0.5u ng=1 m=1"),
    ("NG3N", "sg13_hv_nmos", ("ng3", "ng2", "vss", "vss"), "w=12.0u l=0.6u ng=1 m=1"),
    ("NG4P", "sg13_hv_pmos", ("ngu", "ng3", "vddh", "vddh"), "w=20u l=0.5u ng=1 m=1"),
    ("NG4Q", "sg13_hv_pmos", ("ngu", "uvok", "vddh", "vddh"), "w=20u l=0.5u ng=1 m=1"),
    ("NG4N", "sg13_hv_nmos", ("ngf", "ng3", "ngd", "vss"), "w=55u l=0.6u ng=1 m=1"),
    ("NG4M", "sg13_hv_nmos", ("ngd", "uvok", "vss", "vss"), "w=55u l=0.6u ng=1 m=1"),
    ("ONM", "sg13_hv_nmos", ("outn", "ngf", "vsn", "vss"), "w=20u l=0.6u ng=1 m=80"),
    # output low clamp, gated by u (uvlo) directly
    ("CLM", "sg13_hv_nmos", ("out", "u", "vss", "vss"), "w=120u l=0.6u ng=1 m=1"),
    # on-die decoupling for the predriver edges, damped by RCD
    ("CDE", "sg13_hv_nmos", ("vss", "vdc", "vss", "vss"), "w=10u l=10u ng=1 m=20"),
    # shared reference: resistor-referenced current mirrored to both detectors
    ("UHP1", "sg13_hv_pmos", ("uref", "uref", "vddh", "vddh"), "w=4u l=2u ng=1 m=1"),
    ("UHN", "sg13_hv_nmos", ("urefn", "urefn", "vss", "vss"), "w=20u l=0.6u ng=1 m=1"),
    # VDDH undervoltage detector: mirrored reference current vs. a long-L sense device gated by
    # a VDDH divider (RUH1/RUH2). Its overdrive is set so that the threshold-voltage and
    # mobility temperature drifts largely cancel. uhq high (uhqb low) while VDDH is
    # undervoltage. UHP3, switched in by UHP4 while uhqb is low, adds the hysteresis current
    ("UHP2", "sg13_hv_pmos", ("uhq", "uref", "vddh", "vddh"), "w=4u l=2u ng=1 m=1"),
    ("UHK", "sg13_hv_pmos", ("uhq", "vss", "vddh", "vddh"), "w=0.3u l=20u ng=1 m=1"),
    ("UHNA", "sg13_hv_nmos", ("uhq", "uht", "vss", "vss"), "w=5.1u l=7.5u ng=1 m=1"),
    ("UHP3", "sg13_hv_pmos", ("uhq", "uref", "uhsw", "vddh"), "w=0.85u l=2u ng=1 m=1"),
    ("UHP4", "sg13_hv_pmos", ("uhsw", "uhqb", "vddh", "vddh"), "w=4u l=0.5u ng=1 m=1"),
    ("UH1P", "sg13_hv_pmos", ("uhqb", "uhq", "vddh", "vddh"), "w=6u l=0.6u ng=1 m=1"),
    ("UH1N", "sg13_hv_nmos", ("uhqb", "uhq", "vss", "vss"), "w=3.0u l=0.6u ng=1 m=1"),
    # VDDL undervoltage detector: the same comparison with VDDL on the sense gate, entirely in
    # the VDDH domain. ulq high (ulok low) while VDDL is undervoltage. ULP3/ULP4: hysteresis
    ("ULP2", "sg13_hv_pmos", ("ulq", "uref", "vddh", "vddh"), "w=1.4u l=2u ng=1 m=1"),
    ("ULNA", "sg13_hv_nmos", ("ulq", "vddl", "vss", "vss"), "w=2.5u l=3u ng=1 m=1"),
    ("ULP3", "sg13_hv_pmos", ("ulq", "uref", "ulsw", "vddh"), "w=2.1u l=2u ng=1 m=1"),
    ("ULP4", "sg13_hv_pmos", ("ulsw", "ulok", "vddh", "vddh"), "w=4u l=0.5u ng=1 m=1"),
    ("ULIP", "sg13_hv_pmos", ("ulok", "ulq", "vddh", "vddh"), "w=6u l=0.6u ng=1 m=1"),
    ("ULIN", "sg13_hv_nmos", ("ulok", "ulq", "vss", "vss"), "w=3.0u l=0.6u ng=1 m=1"),
    # u = not (VDDH good and VDDL good) = nand(uhqb, ulok); uvok = not u
    ("UNDP", "sg13_hv_pmos", ("u", "uhqb", "vddh", "vddh"), "w=8u l=0.6u ng=1 m=1"),
    ("UNDQ", "sg13_hv_pmos", ("u", "ulok", "vddh", "vddh"), "w=8u l=0.6u ng=1 m=1"),
    ("UNDN", "sg13_hv_nmos", ("u", "uhqb", "ud", "vss"), "w=8u l=0.6u ng=1 m=1"),
    ("UNDM", "sg13_hv_nmos", ("ud", "ulok", "vss", "vss"), "w=8u l=0.6u ng=1 m=1"),
    ("UVKP", "sg13_hv_pmos", ("uvok", "u", "vddh", "vddh"), "w=20u l=0.6u ng=1 m=1"),
    ("UVKN", "sg13_hv_nmos", ("uvok", "u", "vss", "vss"), "w=10u l=0.6u ng=1 m=1"),
]

#: (name, positive net, negative net, value) -- ideal resistors and 0 V sense sources
TWO = [
    ("RUH0", "uref", "urefn", "220k"),
    ("RUHK", "uhqb", "vss", "10meg"),
    ("RUH1", "vddh", "uht", "1660k"),
    ("RUH2", "uht", "vss", "1140k"),
    ("VSP", "vddh", "vhp", "0"),
    ("VSN", "vsn", "vss", "0"),
    ("RON", "outn", "out", "3"),
    ("ROP", "outp", "out", "1.2"),
    ("RCD", "vddh", "vdc", "15"),
    ("RNG", "ngu", "ngf", "650"),
    ("RPG", "pgu", "pg", "250"),
]

PORTS = ("vddh", "vddl", "vss", "in", "out")

COLS = 8
DX, DY = 240, 200


def render() -> str:
    lines = [
        "* sg13g2-gate-driver -- top-level gate driver (flat, primitive devices only)",
        "* Generated once by design/tools/place_gate_driver.py; this .sch is the source.",
        "* Ports: VDDH=vddh  VDDL=vddl  GND=vss  IN=in  OUT=out",
        "G {}",
        "K {}",
        "V {}",
        "S {}",
        "E {}",
    ]
    placed_ports: set[str] = set()
    index = 0

    def slot():
        nonlocal index
        col, row = index % COLS, index // COLS
        index += 1
        return 400 + col * DX, -400 - row * DY

    def label(net: str, x: int, y: int, stub=(0, 0)) -> None:
        if net in PORTS and net not in placed_ports:
            placed_ports.add(net)
            dx, dy = stub
            lines.append(f"N {x} {y} {x + dx} {y + dy} {{}}")
            lines.append(f"C {{devices/iopin.sym}} {x + dx} {y + dy} 0 0 {{name=port_{net} lab={net}}}")
        lines.append(f"C {{devices/lab_pin.sym}} {x} {y} 0 0 {{name=p{index}_{net} lab={net}}}")

    for name, model, nets, params in MOS:
        x, y = slot()
        lines.append(f"C {{sg13g2_pr/{model}.sym}} {x} {y} 0 0 {{name={name} {params} model={model}}}")
        for net, (px, py) in zip(nets, PINS[model]):
            stub = (-40, 0) if px < 0 else (40, 0) if py == 0 else (0, 40 if py > 0 else -40)
            label(net, x + px, y + py, stub)
    for name, npos, nneg, value in TWO:
        x, y = slot()
        if name.startswith("R"):
            lines.append(f"C {{devices/res.sym}} {x} {y} 0 0 {{name={name} value={value} m=1}}")
            label(npos, x, y - 30, (0, -40))   # P pin, symbol (0, -30)
            label(nneg, x, y + 30, (0, 40))    # M pin, symbol (0, 30)
        else:
            lines.append(f"C {{devices/vsource.sym}} {x} {y} 0 0 {{name={name} value={value}}}")
            label(npos, x, y - 30, (0, -40))  # p pin, symbol (0, -30)
            label(nneg, x, y + 30, (0, 40))   # m pin, symbol (0, 30)
    missing = set(PORTS) - placed_ports
    if missing:  # a port every device pin shares with an earlier iopin would be fine; a port no pin has is not
        raise SystemExit(f"ports without a device pin: {sorted(missing)}")
    lines.append("")
    return "\n".join(lines)


if __name__ == "__main__":
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1] / "gate_driver.sch"
    out.write_text(render())
    print(out)
