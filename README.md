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

**Schematic simulation at P45.** This work belongs to
[issue #3](https://github.com/2AMLogic/sg13g2-gate-driver/issues/3).
The [schematic](design/gate_driver.sch) and [generated netlist](design/gate_driver.spice)
contain 66 MOS instances, nine ideal resistors and two zero-volt current
probes. [The design notes](design/README.md) explain the circuit. The results
exclude resistor process, temperature and mismatch variation. Physical
resistors, layout and extraction remain open.

### P45 results

The [summary](sim/p45-summary.md) and [per-point table](sim/p45-points.csv)
cover 62 benches at 45 points each and list every missed row.
See [the switching and backfeed comparison](sim/current-convergence.md),
[the ramp comparison](sim/ramp-convergence.md),
[the sequence comparison](sim/sequence-convergence.md), [run notes](sim/run-notes.md)
and [reproduction commands](sim/README.md). Only SOA.1 is ratified.
Every other limit below is proposed, and no limit changed.

**Ratified row**

- **SOA.1 passes at every applicable point of all 61 benches that screen
  stress** (every bench except `iq`), including
  2 nH in all three leads, in each lead alone, and 1 nH in all three. SOA.1
  covers HV gates at 27 °C only. The largest gate voltage there is 3.286 V
  against 3.30 V (`xlsp2`, ff, 3.15 V, 0 nH). Solver settings move that value
  by about 0.2 mV. The previous
  circuit violated this row at five points per swing with 2 nH leads.

**Gate voltage at 125 °C: a regression**

At ff, 125 °C, 3.15 V the gates of `xlsp2` and `xbbp1` now exceed 3.30 V. This
breaks the proposed SOA.2 row, which covers the temperatures outside SOA.1.
With full-swing input the peak is 3.3039 V at 0 nH (`sw_full_l0`), 3.3034 V
with 2 nH in VDDH alone, 3.3032 V with 2 nH in OUT alone and 3.3007 V with
1 nH in all leads. The toggling power sequences reach 3.3028 V. SOA.3, SOA.5
and SOA.6 also fail at 0 nH at this point. The previous circuit passed every
stress row at 0 nH at all 45 points, with a peak of 3.264 V.

**Proposed rows that pass at all points**

- Delay, edge times and levels (TIM.1–4) in all 12 switching benches. The
  slowest delay is 19.02 ns (logic-limit swing, 2 nH, ss, 125 °C, 2.85 V).
- Drive at 27 °C: at least 231 mA source and 266 mA sink. Off-leg charge is
  at most 0.12 pC. Static current is at most 18.9 µA on VDDH.
- Output hold (UVL.9): at most 26.8 mV with 5 mA forced in.
- Assertion at 1 V/µs (UVL.10): at most 413 ns on a VDDH step, 99 ns on a
  VDDL step and 436 ns in the power sequences. When one rail falls alone at
  1 V/ms, OUT is low within 55 ns of the threshold, with up to 50 ns of
  threshold rounding error.
- Tracking after release (UVL.7, UVL.11) in every rail order.
- Rail-absent currents (IN.2) against the proposed design targets.

**Level-shifter latch.** Both initial latch states give the same OUT release
and assertion thresholds at all 45 points, and OUT follows the detector.

**Proposed rows that miss**

| Row | Result |
|---|---|
| UVL.1, UVL.2 (VDDH thresholds) | 27/45 points each. Release spans 2.235–2.658 V and assertion 2.021–2.516 V |
| UVL.4, UVL.5 (VDDL thresholds) | 41/45 and 42/45. Release spans 0.878–1.022 V and assertion 0.712–0.897 V |
| UVL.6 (VDDL hysteresis) | 39/45, lowest 114.6 mV against 120 mV |
| UVL.8, UVL.10, both rails falling together at 1 V/ms with IN high | 0/45. OUT falls 21–61 µs after the threshold read on the matching ramp |
| DT.1 with 1 nH in all leads | 44/45 per swing, 492 ps against 500 ps (ff, −40 °C, 3.15 V) |
| Output undershoot with 2 nH in all leads | 44/45 per swing, −0.155 V against −0.15 V (fs, −40 °C, 3.15 V) |
| SOA.2, 3, 5, 6, 7 | Listed by bench in the summary. SOA.2 reaches 3.304 V (above). The largest others are 3.506 V VDS on `xng4n` (`pwr_lfirst_ms_lo`, sf, −40 °C, 3.15 V) and 0.463 V body forward bias on `xbbp4` (`pwr_hfirst_us_lo3`, ss, −40 °C, 3.15 V) |

The VDDH threshold spread is wider than its proposed band, so recentring
alone cannot fix it. The shared-ramp UVL.10 miss follows from the VDDL
threshold moving with VDDH by 0.07–0.10 V/V. The matching ramp holds VDDH
constant, while here both rails fall together.

### Work remaining in issue #3

- The missed proposed rows above.
- A stress screen on the `iq` bench.
- IN.2 needs a sourced injection rating (G7). This repo has none.
- Further characterization: the IN.1 sweep, named FET and load endpoints,
  P75, mismatch, and resistor corners once real resistors replace the ideal ones.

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
