# design

Schematics (xschem). `gate_driver.sch` is the top-level gate driver of issue
#3: one flat sheet with 66 `sg13_hv`/`sg13_lv` MOS instances, nine ideal
resistors and two zero-volt sense sources. Every pin is
labelled with its net. Ports use `iopin` symbols (`VDDH` = `vddh`, `VDDL` =
`vddl`, `GND` = `vss`, `IN` = `in`, `OUT` = `out`; the stress checker refuses a
device net named `gnd`). `tools/place_gate_driver.py` wrote the sheet once from
its instance table; the `.sch` is the source — edit it (or the table) and
re-netlist.

```
export PDK_ROOT=/path/to/IHP-Open-PDK
symbols="$PDK_ROOT/ihp-sg13g2/libs.tech/xschem"
klt netlist design/gate_driver.sch -o design/gate_driver.spice \
    --pdk ihp-sg13g2 --symbol-path "$symbols" --rcfile "$symbols/xschemrc"
klt netlist design/gate_driver.sch -o design/gate_driver.spice --check \
    --pdk ihp-sg13g2 --symbol-path "$symbols" --rcfile "$symbols/xschemrc"   # exit 3 = drifted
```

`gate_driver.spice` (committed) is what `sim/tools/build_benches.py` embeds in
every bench. `VSP`/`VSN` are 0 V sense sources in the output devices' source
leads for the shoot-through rows.

## How the circuit meets its limits

- **Supply ringing (SOA.1).** The output devices used to switch fully on in
  about 0.5 ns. Load current then decayed through the 2 nH supply leads and
  the on-die supply rang above 3.30 V. `RNG` (650 Ω) and `RPG` (250 Ω) in the
  final gate drivers now set the turn-on slew of `ONM` and `OPM`. `RON` (3 Ω)
  and `ROP` (1.2 Ω) in the output legs damp the lead and load resonance.
  Turn-off bypasses both gate resistors, so the dead-time is kept.
  `CDE` (20 devices of 10 µm × 10 µm) and `RCD` (15 Ω) carry the predriver
  edges on die.
- **Shifter latch.** With `VDDL` at 0 V nothing drives the latch `a`/`b`.
  `LSR` now pulls `b` low whenever `u` reports undervoltage on either rail,
  so the latch always leaves undervoltage in the output-low state.
- **Undervoltage detectors.** Both compare a mirrored reference current with
  a long-channel sense device and run entirely from `VDDH`, so the `VDDL`
  decision is valid with `VDDL` at 0 V. `UHP3`/`UHP4` and `ULP3`/`ULP4` switch
  in an extra mirror current for hysteresis.
- **Receiver.** `IN` drives the first low-voltage inverter directly. Its
  oxide limit is 1.65 V and the largest `IN` is 1.32 V.

## Ideal resistors

| Name | Value | Use |
|---|---|---|
| `RUH0` | 220 kΩ | reference current |
| `RUHK` | 10 MΩ | pull-down on `uhqb` |
| `RUH1`, `RUH2` | 1.66 MΩ, 1.14 MΩ | `VDDH` divider |
| `RON`, `ROP` | 3 Ω, 1.2 Ω | output legs |
| `RNG`, `RPG` | 650 Ω, 250 Ω | output gate slew |
| `RCD` | 15 Ω | on-die decoupling |

These are fixed ideal resistors. The simulated thresholds, IQ, delays,
dead-times and ringing exclude resistor process spread, temperature
coefficients and mismatch. There is no `rppd` model in this design. `RON`
and `ROP` carry the full load current, so their layout also has to meet the
metal and resistor current limits.
