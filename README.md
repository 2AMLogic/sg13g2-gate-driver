# sg13g2-gate-driver

A cMOS power-stage gate driver on the [IHP SG13G2](https://github.com/IHP-GmbH/IHP-Open-PDK) open PDK,
designed by AI agents driving
[klayout-tools](https://github.com/2AMLogic/klayout-tools) and the open-source
flow — xschem + ngspice, with layout, DRC, and LVS through klayout-tools.

The design targets a 1.2 V PWM input and a high-current 3.0 V CMOS output at a
1.0 nF reference load (proposed switching interval 0.8–1.5 nF), with undervoltage lockout (UVLO) on both rails.

## Status

```
Area (measured, post-layout): not yet measured
Design stage: schematic-sim
```

<!-- The two fields above are correct as they stand for a repo where nothing is
     built yet, so there is nothing to fill in here — only to keep current. They
     are a fixed-location summary a chip-level integrator reads without parsing
     the prose below, so the keys, their spelling, and their order do not change.

     Area (measured, post-layout): the as-built area of a DRC-clean,
     LVS-matched layout, as a number with units (e.g. 1.059 mm²), taken from
     this repo's own committed measurement. Never a target, a plan, or an
     estimate. The Macro area row below gives the target and its status.
     Until a layout exists, the literal "not yet measured".

     Design stage: exactly one token, from this ladder, in order —
     spec | schematic-sim | layout-DRC-LVS-clean | extracted-verified | silicon
     — describing what this repo has produced and recorded evidence for, never
     what it is aiming at. One token; not a range, not a hedge, not prose. -->

**Schematic-sim stage (issue #3).** The first gate driver schematic exists
([`design/gate_driver.sch`](design/gate_driver.sch), netlisted by `klt netlist`
to [`design/gate_driver.spice`](design/gate_driver.spice)) and is simulated by
the benches under [`sim/`](sim/) — switching, quiescent current and UVLO
threshold ramps over the proposed P45 grid. Nothing is laid out, taped out or
measured.

**What the schematic is** (one flat sheet, 68 devices, all `sg13_hv`/`sg13_lv`):

- **Input receiver** (`sg13_lv`): a pass gate held by `VDDL`, then two
  inverters give full-swing `IN`/`INB` at the logic rail. With `VDDL` absent
  the pass gate is off, so an input driven to 1.32 V has no path into the
  `VDDL` pin (IN.2).
- **Level shifter**: cross-coupled `sg13_hv` PMOS load with `sg13_hv` NMOS
  pull-downs and NMOS keepers, driven by the LV receiver.
- **Break-before-make**: two cross-coupled NOR gates (`pgb = a ∨ ng`,
  `ng = b ∨ pgb`) separate the output devices' gate signals by one gate delay
  (MOS-capacitor loads `BBC1`/`BBC2` set ~1 ns); tapered chains drive the
  output gates. The last gate of each chain is a NAND with the UVLO signal,
  so `PG` is forced high and `NGF` low while either rail is undervoltage.
- **Output stage**: `sg13_hv` PMOS 2.4 mm / NMOS 1.2 mm (non-overlapping),
  plus a 120 µm `sg13_hv` NMOS low clamp gated by UVLO. `VSP`/`VSN` are 0 V
  sense sources in the output devices' source leads (ST.1–ST.2).
- **Dual-rail UVLO**: one resistor-referenced current mirrored to two
  current-mode detectors — a long-L `sg13_hv` NMOS gated by 0.357 `VDDH` and one
  gated by `VDDL` — each with a ratiometric hysteresis device, a level shift
  into the `VDDH` domain, and a NAND (`U`) that is high while either rail is
  undervoltage. The reference is device-threshold based, not a bandgap: the
  `VDDH` release moves from about 1.95 V (ff, 125 °C) to 2.70 V (ss, −40 °C),
  so every point still releases at the 2.85 V low line but the proposed UVL.1–3
  bands are not met at the corners (see `sim/p45-summary.md`). `GND` is the net `vss` (the stress checker refuses a device
  net named `gnd`); `OUT`, `VDDH` and `VSS` are separate nets so the ringing
  benches can put inductance in each path.

**How it is run.** `python3 sim/tools/build_benches.py` renders every bench
(`sim/<slug>/testbench/`) from the committed netlist; `klt netlist --check`
is the staleness gate for the netlist against the schematic. Each experiment
is a harness run (`python3 -m harness.cli run <slug> --backend batch`) that
ships the composed P45 decks to the Spot batch fleet as one `klt sim`
deck-list request ([`sim/harness/batch.py`](sim/harness/batch.py)); the
per-point logs, decks and stress reports come back into the harness's
append-only record under `sim/<slug>/records/`. Raw waveforms stay local
([`sim/evidence.json`](sim/evidence.json)).

**P45 evidence** (45 points: 5 MOS corners × −40/27/125 °C × LL/NOM/HH,
simulated on the batch fleet; every point's value, limit and verdict is in
[`sim/p45-summary.md`](sim/p45-summary.md), each experiment's record under
`sim/<slug>/records/`):

- **Switching, 1.0 nF, 0 nH** (`sw_full_l0`, `sw_lim_l0`): the full-swing bench
  passes every proposed row at all 45 points (delay ≤ 19.7 ns, rise ≤ 13.9 ns,
  fall ≤ 9.8 ns, dead-time 0.66–1.9 ns, shoot-through ≤ 17 pC and ≤ 4 mA per
  edge, output excursion within ±7 mV); DT.1 reads 0.496 ns at one fast point
  (ff/−40 °C/3.15 V). The logic-limit swing misses TIM.1 at one point (20.5 ns
  at ss/−40 °C/2.85 V). DRV.1–2 at 27 °C: peak source ≥ 220 mA, peak sink
  ≥ 290 mA on every point.
- **Ringing, 2 nH** (`sw_full_l2`, `sw_lim_l2`): every point simulates; the
  10–90 % edge-time measurements cross the ringing multiple times at some
  points and are not graded there.
- **Quiescent current** (`iq`): `VDDH` ≤ 20.7 µA and `VDDL` ≤ 11 nA at 27 °C
  on all 15 graded points (IQ.1–2 proposed).
- **Rail-absent** (`seq_*`): `OUT` stays ≤ 2 mV while a rail is absent and
  the settled and pulse currents into `IN` and into the absent rail's source
  are under 30 µA peak and 20 nA settled on all 45 points (IN.2 proposed).
- **UVLO ramps** (`uvh_*`, `uvl_*`, 1 V/ms): the detectors release and assert
  on every point with hysteresis, sub-µs assertion and complete release, and
  `OUT` ≤ 0.2 V while undervoltage; the proposed UVL.1–6 threshold bands are
  **not** met at the process/temperature corners (the `VDDH` release spans
  1.99–2.70 V, the `VDDL` release 0.70–0.94 V), see below.
- **Terminal stress** (`*_soa`): every device pair at every solver sample over
  a switching cycle and the UVLO ramps, scored against SOA.1 (ratified) and
  the proposed SOA.3–6 screens in the records.

**Known gaps of this milestone** (all recorded, none relaxed): the UVLO
reference is device-threshold based, so its thresholds move with process and
temperature far more than the proposed bands allow — meeting UVL.1–6 needs a
bandgap-class reference; the startup/shutdown order matrix, 1 V/µs ramps,
UVL.9 hold strength, the IN.2 "time above the sustained limit" metric, P75
cross points, mismatch Monte Carlo, the single-lead and 1 nH ringing setups,
and `rppd` resistor corners are not run yet.

**Not being built yet, and what it waits on:**

- **Output stage layout.** Waits for transient SOA and peak-current sizing
  plus `TopMetal1`/`TopMetal2` electromigration checks.
- **UVLO reference upgrade.** Reuses [`sg13g2-bandgap`](https://github.com/2AMLogic/sg13g2-bandgap)
  or an equivalent to meet the proposed UVL bands.
- **High-current output layout.** Waits for transient SOA and peak-current
  sizing plus `TopMetal1`/`TopMetal2` electromigration checks.

## Built agent-native

Every specification, decision record, testbench, and line of documentation in
this repo is produced by AI agents working from a ratified spec and an
append-only evidence trail — not human-authored work that agents merely
assisted with. Verification is the product: every claim traces to a recorded
result. Where the agents hit friction with the open-source tooling — most often
[klayout-tools](https://github.com/2AMLogic/klayout-tools) — that friction gets
filed as a public issue against the tool itself, so the fix benefits everyone
using IHP SG13G2, not just this repo.

## Target specification (partially ratified)

The [target specification](spec/target-spec.md) gives the full verification
conditions and identifies the rows that take effect on merge.
[DR-0001](spec/decision-records/DR-0001-target-spec.md) describes the evidence
still needed for the proposed bounds, including their stretch values.
The proposed driver rail needs an external supply regulated to 2.85–3.15 V
at the pins under load. A direct 3.3 V supply exceeds that range.

| Parameter | Target | Stretch |
|---|---|---|
| Supplies | `VDDL` 1.2 V ± 10 %. Proposed `VDDH` range 2.85–3.15 V, including ripple and transients | — |
| Logic input | 1.2 V logic. Proposed 0–1.32 V input range, including above `VDDL` and with power off (IN.1–IN.2) | — |
| Output load | Proposed 0.8–1.5 nF for switching and ringing, 1.0 nF reference, plus a CSD13202Q2 FET bench (SUP.5) | — |
| Board and package | ≤ 2 nH in each of `OUT`, `VDDH` and `GND`; ≥ 100 nF board decoupling with ESL ≤ 1 nH | — |
| Junction temperature and switching frequency | Proposed −40 to 125 °C. Switching ≤ 1 MHz | — |
| Peak source / sink current (1.0 nF, 27 °C) | Proposed ≥ 150 mA / ≥ 200 mA | ≥ 300 mA |
| Propagation delay and 10–90 % edge times (1.0 nF, PVT) | Proposed ≤ 20 ns delay, ≤ 18 ns rise and fall | ≤ 12 ns delay, ≤ 10 ns rise and fall |
| Dead-time and shoot-through per edge | Proposed 0.5–5 ns, ≤ 0.15 nC and ≤ 50 mA | ≤ 0.05 nC |
| UVLO trip points | Proposed rising/falling bands of 2.40–2.70 V / 2.20–2.55 V on `VDDH` and 0.85–1.00 V / 0.70–0.88 V on `VDDL`. Proposed hysteresis ≥ 120 mV | — |
| UVLO output clamp | Proposed `OUT` ≤ 0.20 V while either rail is undervoltage, after the assertion interval on a falling crossing (UVL.8, UVL.10) | — |
| Static current (27 °C, either input state) | Proposed ≤ 60 µA on `VDDH`, ≤ 10 µA on `VDDL` | ≤ 30 µA on `VDDH` |
| Latch-up and electromigration | Proposed double guard rings, well ties within 20 µm and an injection-current check (LT.1). Proposed peak and RMS current-density limits (EM.1–EM.2) | — |
| Device stress | SOA.1 applies the published gate-source maxima in the usual drive polarity at the stated temperatures and gate lengths. Reverse gate bias and other stress limits are proposed | — |
| Macro area | Proposed ≤ 0.060 mm² | ≤ 0.035 mm² |

An EE reviewer and a market reviewer follow centrally pinned instructions and
must both approve the PR's current head before it can merge. The reviewers must
be distinct, and neither may have authored the PR or the design. A new push
restarts both reviews. The operator can veto within 24 hours after the merge.
See the [ratification rules](CLAUDE.md).

## Repo layout

```
design/        schematics (xschem)
layout/        physical verification (DRC/LVS) + its tooling; artifact locations set by the adopted flow
measurements/  silicon characterization (empty until tape-out)
sim/           analog testbenches + PVT corner results
spec/          ratified spec + decision records
```

## License

Apache License 2.0 — see [LICENSE](LICENSE).
