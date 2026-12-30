# sg13g2-gate-driver

A cMOS power-stage gate driver on the [IHP SG13G2](https://github.com/IHP-GmbH/IHP-Open-PDK) open PDK,
designed by AI agents driving
[klayout-tools](https://github.com/2AMLogic/klayout-tools) and the open-source
flow — xschem + ngspice, with layout, DRC, and LVS through klayout-tools.

The design targets a 1.2 V PWM input and a high-current 3.0 V CMOS output at a
1.0 nF reference load, with undervoltage lockout (UVLO) on both rails.

## Status

```
Area (measured, post-layout): not yet measured
Design stage: spec
```

<!-- The two fields above are correct as they stand for a repo where nothing is
     built yet, so there is nothing to fill in here — only to keep current. They
     are a fixed-location summary a chip-level integrator reads without parsing
     the prose below, so the keys, their spelling, and their order do not change.

     Area (measured, post-layout): the as-built area of a DRC-clean,
     LVS-matched layout, as a number with units (e.g. 1.059 mm²), taken from
     this repo's own committed measurement. Never a target, a plan, or an
     estimate — the ratified bound is the AREA row of the target-specification
     table below. Until a layout exists, the literal "not yet measured".

     Design stage: exactly one token, from this ladder, in order —
     spec | schematic-sim | layout-DRC-LVS-clean | extracted-verified | silicon
     — describing what this repo has produced and recorded evidence for, never
     what it is aiming at. One token; not a range, not a hedge, not prose. -->

**Just opened, specification phase.** Nothing is designed yet, nothing has been
taped out, and nothing has been measured.

**What does not exist yet:** no schematic, no testbench, no simulation, no layout. `sim/harness/` has not run IHP SG13G2 models yet (issue #2).

**Not being built yet, and what it waits on:**

- **Output stage.** Size the devices for the peak currents and control slew so bounce and ringing fit the 150 mV budget above the 3.15 V maximum `VDDH` ([spec](spec/target-spec.md), §1).
- **UVLO reference.** Reuses [`sg13g2-bandgap`](https://github.com/2AMLogic/sg13g2-bandgap) or a self-biased threshold comparator verified across −40 °C to 125 °C.
- **High-current output layout.** Waits for transient SOA and peak-current sizing plus `TopMetal1`/`TopMetal2` electromigration checks.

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
still needed for the proposed operating envelope, verification grid,
device limits and circuit-dependent bounds.

| Parameter | Target | Stretch |
|---|---|---|
| Supplies | `VDDL` 1.2 V ± 10 %. Proposed `VDDH` range 2.85–3.15 V, including ripple and transients | — |
| Logic input | 1.2 V logic, 0–1.32 V absolute input range including power-off | — |
| Output load | 1.0 nF reference load only for switching and ringing | — |
| Board and package | ≤ 2 nH in each of `OUT`, `VDDH` and `GND`; ≥ 100 nF board decoupling with ESL ≤ 1 nH | — |
| Junction temperature and switching frequency | Proposed −40 to 125 °C. Switching ≤ 1 MHz | — |
| Peak source / sink current (1.0 nF, 27 °C) | Proposed ≥ 150 mA / ≥ 200 mA | ≥ 300 mA |
| Propagation delay; 10–90 % edge times (1.0 nF, PVT) | ≤ 20 ns; ≤ 18 ns | ≤ 12 ns; ≤ 10 ns |
| Dead-time and shoot-through per edge | Proposed 0.5–5 ns, ≤ 0.15 nC and ≤ 50 mA | ≤ 0.05 nC |
| UVLO trip points | Proposed rising/falling bands of 2.40–2.70 V / 2.20–2.55 V on `VDDH` and 0.85–1.00 V / 0.70–0.88 V on `VDDL`. Proposed hysteresis ≥ 120 mV | — |
| UVLO output clamp | `OUT` ≤ 0.20 V while either rail is undervoltage (spec UVL.8) | — |
| Static current (27 °C, either input state) | ≤ 60 µA on `VDDH`, ≤ 10 µA on `VDDL` | ≤ 30 µA on `VDDH` |
| Latch-up, stress, electromigration | double guard rings on HV output devices; terminal and current-density limits of spec §5–§6 | — |
| Macro area | ≤ 0.060 mm² | ≤ 0.035 mm² |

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
