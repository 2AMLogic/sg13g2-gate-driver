# sim

Testbenches and PVT corner results (ngspice). `harness/` is the sim harness
(see [harness/README.md](harness/README.md)). `smoke/` is a single-point
harness bring-up bench, not the gate driver and not PVT coverage.

## Gate-driver benches (issue #3)

Every experiment is a flat netlist fragment = the DUT ([`design/gate_driver.spice`](../design/gate_driver.spice),
the `klt netlist` output of the schematic) + stimulus, rendered by
`tools/build_benches.py` into `<slug>/testbench/`. The P45 grid is
`VDDH` 2.85/3.00/3.15 V (the manifest's 3.00 V +/-5 %) with the paired
`VDDL` 1.08/1.20/1.32 V (`params.vddl_val = 1.2 + 0.8 (vdd_val - 3.0)`),
five MOS corners and -40/27/125 C.

| Slug | Stimulus | Rows |
|---|---|---|
| `sw_full_l0`, `sw_lim_l0` | IN 0 <-> VDDL and 0.3 <-> 0.7 VDDL, 1 MHz, 1.0 nF, 0 nH, third cycle | DRV.1-2, TIM.1-4, DT.1, ST.1-2, section-1 excursion |
| `sw_full_l2`, `sw_lim_l2` | same, 2 nH in OUT/VDDH/GND with 100 nF + 1 nH ESL board decoupling | same (DRV reported, not graded) |
| `sw_*_soa` | one switching cycle of each setup, every device pair exported | section 5 terminal stress at every solver sample |
| `iq` | OUT open, IN = 0 then VDDL, 20 us settling | IQ.1-2 (graded at 27 C) |
| `uvh_hi`, `uvh_lo` | VDDH 0 -> supply -> 0 at 1 V/ms, IN = VDDL and 0.7 VDDL | UVL.1-3, UVL.8, UVL.10, release completion |
| `uvh_hi_soa` | same ramp, every device pair exported | section 5 stress through the ramp |
| `uvl_track`, `uvl_07` | VDDL ramp at 1 V/ms, IN = VDDL(t) and 0.7 VDDL(t) | UVL.4-6, UVL.8, UVL.10, release completion |
| `uvl_track_soa` | same ramp, every device pair exported | section 5 stress through the ramp |
| `seq_vddl_absent_toggle`, `seq_vddl_absent_hi` | VDDL = 0 while VDDH cycles at 1 V/us; IN toggling 0 <-> 1.32 V or held | UVL.8, IN.2 backfeed (IN, VDDL pin) |
| `seq_vddh_absent_toggle` | VDDH = 0 while VDDL cycles at 1 V/us; IN toggling | UVL.8, IN.2 backfeed (IN, VDDH pin) |
| `probe` | device probe: VGS at 1 uA and saturation current of the four MOS families | record only |

```
klt netlist design/gate_driver.sch -o design/gate_driver.spice \
    --pdk ihp-sg13g2 --symbol-path "$PDK_ROOT/ihp-sg13g2/libs.tech/xschem"
klt netlist design/gate_driver.sch -o design/gate_driver.spice --check ...   # staleness gate
python3 sim/tools/build_benches.py [--check]                                  # render / verify benches
python3 -m harness.cli run <slug> --backend batch --subset-reason "<P45 justification>"
python3 sim/tools/summarize.py [--check]                                      # sim/p45-summary.md
```

`--backend batch` ships each experiment's 45 composed decks to the Spot
batch fleet as one `klt sim` deck-list request (`harness/batch.py`); the
PDK is named through `$PDK_ROOT/ihp-sg13g2/...` so the runner resolves its
own install. `--backend local` (default) runs the same decks here. Raw
waveforms and logs stay local (`evidence.json`); the records under
`<slug>/records/`, the netlist snapshots and the frozen inputs are the
committed evidence.

## Pins

IHP-Open-PDK **v0.3.0** and **ngspice >= 46** (`toolchain.json`); OSDI models
compiled from that PDK's Verilog-A by OpenVAF-Reloaded v24.0.1mob, whose
download (with libLLVM 21 on Linux) is sha256-checked by `tools/build-osdi.sh`.

## Reproduce

From the repo root (Linux needs `curl`, `dpkg-deb`, `git`):

```
git clone --depth 1 --branch v0.3.0 --filter=blob:none --sparse \
    https://github.com/IHP-GmbH/IHP-Open-PDK.git /tmp/IHP-Open-PDK
git -C /tmp/IHP-Open-PDK sparse-checkout set \
    ihp-sg13g2/libs.tech/ngspice ihp-sg13g2/libs.tech/verilog-a
export PDK_ROOT=/tmp/IHP-Open-PDK PDK=ihp-sg13g2

sim/tools/build-osdi.sh            # build, then check the models load
sim/tools/build-osdi.sh --check    # check only

cd sim
python3 -m harness.cli run smoke --no-write
python3 -m harness.cli run smoke \
    --subset-reason "Harness bring-up smoke: one point (tt, 27 C, VDDH 3.0 V, VDDL 1.2 V) by design"
python3 -m harness.cli run sw_full_l0 --corners tt --subset-reason "..."   # one experiment, nine points, local
```

A wrong or unidentifiable PDK revision, an older ngspice, or a missing,
unloadable or wrong OSDI model stops the run before simulation with the reason.
`build-osdi.sh` also refuses to build from a PDK at an unpinned revision.

## Tests (no PDK or ngspice needed)

```
python3 -m unittest discover -s sim/tests -t sim
```
