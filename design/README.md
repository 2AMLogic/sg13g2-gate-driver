# design

Schematics (xschem). `gate_driver.sch` is the top-level gate driver of issue
#3: one flat sheet with 70 `sg13_hv`/`sg13_lv` MOS instances, four ideal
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

The UVLO reference and divider use `RUH0` (220 kΩ), `RUHK` (10 MΩ),
`RUH1` (1.8 MΩ) and `RUH2` (1 MΩ). These are fixed ideal resistors.
The simulated UVLO thresholds and IQ exclude resistor process spread,
temperature coefficients and mismatch. There is no `rppd` model in this design.
