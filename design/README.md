# design

Schematics (xschem). `gate_driver.sch` is the top-level gate driver of issue
#3: one flat sheet of `sg13_hv`/`sg13_lv` devices (no subcircuits), every pin
labelled with its net, ports as `iopin` symbols (`VDDH` = `vddh`, `VDDL` =
`vddl`, `GND` = `vss`, `IN` = `in`, `OUT` = `out`; the stress checker refuses a
device net named `gnd`). `tools/place_gate_driver.py` wrote the sheet once from
its instance table; the `.sch` is the source — edit it (or the table) and
re-netlist.

```
export PDK_ROOT=<pdk root>
klt netlist design/gate_driver.sch -o design/gate_driver.spice \
    --pdk ihp-sg13g2 --symbol-path "$PDK_ROOT/ihp-sg13g2/libs.tech/xschem"
klt netlist design/gate_driver.sch -o design/gate_driver.spice --check \
    --pdk ihp-sg13g2 --symbol-path "$PDK_ROOT/ihp-sg13g2/libs.tech/xschem"   # exit 3 = drifted
```

`gate_driver.spice` (committed) is what `sim/tools/build_benches.py` embeds in
every bench. `VSP`/`VSN` are 0 V sense sources in the output devices' source
leads for the shoot-through rows.
