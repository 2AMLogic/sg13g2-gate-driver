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

**Schematic simulation is partial.** This work covers part of
[issue #3](https://github.com/2AMLogic/sg13g2-gate-driver/issues/3).
The [schematic](design/gate_driver.sch) and [generated netlist](design/gate_driver.spice)
contain 70 MOS instances, four ideal resistors (RUH0, RUHK, RUH1 and RUH2)
and two zero-volt current probes. A low-voltage receiver drives a level
shifter and interlocked output chains. Two current-mode UVLO detectors
control the final gates and the low clamp. UVLO and current results exclude
resistor process and temperature variation. Physical resistor implementation,
layout and extraction remain open.

### P45 results

The [summary](sim/p45-summary.md) and [per-point table](sim/p45-points.csv)
cover 14 benches at 45 points each. All 630 simulations completed.
Both switching swings use the §2 maximum step of 100 ps.
See [the switching and backfeed comparison](sim/current-convergence.md),
[run notes and the ringing replay](sim/run-notes.md)
and [reproduction commands](sim/README.md).

- At 0 nH, both input swings pass terminal stress at all 45 points.
  Both meet proposed DT.1 and ST.1–2. The shortest falling dead-time is
  508.9 ps at ff, −40 °C, 3.15 V, just above the 500 ps minimum.
  Logic-limit rising delay reaches 20.487 ns at ss, −40 °C, 2.85 V.
  Drive and quiescent current meet the proposed limits at all 15 applicable
  27 °C points. The lowest source and sink currents are 259 and 371 mA.
  Static current peaks at 20.736 µA on VDDH and 43.216 nA on VDDL.
  Worst off-leg charge and current are 0.2032 pC and 0.9945 mA.
- With 2 nH each in VDDH, GND and OUT, neither swing passes the complete
  stress checks at any point. Five points per swing show ratified SOA.1
  violations. At −40 °C with full swing, all completed refinements put
  `xul1n` VDS above 1.65 V at ff, 3.15 V and `xopm` VGD magnitude above
  3.30 V at ss, 3.00 V. The smallest `xopm` excess is only 33 µV, so
  its grade remains sensitive to numerical error. OUT ranges from −0.502 to 3.492 V. The proposed 3.30 V
  transient ceiling passes at 35/45 points per swing. Both swings
  miss the proposed rising delay limit. Relative to die GND, on-die VDDH dips
  to 1.852 V and VDDL to 0.010 V, both below the UVLO thresholds, and IN
  reaches −1.214 V. Inductive off-leg currents are
  diagnostic. A replay of the old 447 mA peak showed the PMOS turning
  back on. Adding the missing OUT inductor suppressed that second turn-on
  at the replayed point.
- On both VDDH ramps, release meets the proposed band at 18/45 points,
  assertion at 27/45 and hysteresis at 21/45. Terminal stress passes at
  42/45. At ss, −40 °C, all three supplies exceed the proposed 0.30 V
  forward-bias limit on `xlsp2` (0.310 V).
- **Open design defect.** VDDL at zero leaves the level-shifter latch
  undriven. On both VDDL ramps, the detector trips in the proposed release
  band at 24/45 points. With the latch initially high, OUT releases in
  band at 24/45 and hysteresis meets its target at only 1/45. With the
  latch initially low, OUT waits for the shifter. Release then appears
  in band at 37/45, masking 16 low trips. At fs, 125 °C, 3.15 V with IN
  tracking VDDL, the detector trips at 0.654 V and OUT releases at 0.856 V.
- Each VDDL ramp passes terminal stress at 31/45 points. The largest peak
  is 3.470 V on `xuh1n` VDS at ss, −40 °C, 3.15 V, above the proposed
  SOA.5 limit. None of the six ramps shows a ratified SOA.1 violation.
  The [solver comparison](sim/ramp-convergence.md) includes both integration
  methods at the worst points. The widest P45 step across a measured
  ramp event is 0.165 ns.
- All 135 absent-rail runs pass the measured UVL.8 and IN.2 checks.
  The largest graded peak and windowed mean magnitudes are 42.383 µA and
  1.129 nA. The largest mean into an absent rail is 0.3804 nA.
  Averaging starts 100 ns after the start of the last toggle edge.

### Work remaining in issue #3

Resolve stress and functional failures. Complete
startup and shutdown in both supply orders at both rates, including IN low
during ramps and absent-rail tests. Check UVL.7 and UVL.11 tracking, UVL.9
with an active 5 mA load and UVL.10 on fast ramps. Slow-ramp assertion
timing is diagnostic. Measure IN.2 time above the sustained limit, check
injection ratings and collect stress across all sequences. Add separate
2 nH lead tests and a combined 1 nH test. Further characterization includes
the IN.1 sweep, named FET and load endpoints, P75, mismatch and passive corners.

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
