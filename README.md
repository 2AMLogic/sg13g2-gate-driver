# sg13g2-gate-driver

A cMOS power-stage gate driver on the [IHP SG13G2](https://github.com/IHP-GmbH/IHP-Open-PDK) open PDK,
designed by AI agents driving
[klayout-tools](https://github.com/2AMLogic/klayout-tools) and the open-source
flow — xschem + ngspice, with layout, DRC, and LVS through klayout-tools.

It level-shifts a 1.2 V core PWM logic input to a high-current 3.3 V CMOS gate-drive output stage with under-voltage lockout (UVLO) and dead-time protection, charging and discharging 1.0 nF power-switch loads cleanly while clamping the output low whenever either rail is under-voltage.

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

**What does not exist yet:** no schematic, no design testbench, no layout. The only simulation is a single-point harness smoke bench ([`sim/smoke/`](sim/smoke/)), which is not the gate driver and supports no spec row.

**Not being built yet, and what it waits on:**

- **High-side driver rail (`VDDH`) and SOA ceiling.** Sibling drivers ([`gf180-gate-driver`](https://github.com/2AMLogic/gf180-gate-driver) and [`sky130-gate-driver`](https://github.com/2AMLogic/sky130-gate-driver)) drive 5.0 V swings using 5 V FETs; IHP SG13G2 `sg13_hv` devices are rated to 3.3 V `VGS` at 27 °C, so `VDDH` nominal/tolerance and UVLO trip windows must be set inside the SG13G2 HV safe-operating envelope (issue #1).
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

## Target specification (DRAFT — engineering to ratify, see issue #1)

| Parameter | Target | Stretch |
|---|---|---|
| Supplies (`VDDL` logic / `VDDH` driver) | OPEN. `VDDL`: 1.2 V ± 10 % (`sg13_lv`); `VDDH`: 3.0 V – 3.3 V (`sg13_hv` `|VGS| ≤ 3.3 V` ceiling; upper tolerance decided in issue #1) | — |
| Peak source / sink current (`C_LOAD = 1.0 nF`, 27 °C) | ≥ 150 mA source and ≥ 200 mA sink within `sg13_hv` SOA | ≥ 300 mA |
| Propagation delay & 10 %–90 % edge times (`C_LOAD = 1.0 nF`) | `t_pd ≤ 20 ns`; `t_r`, `t_f ≤ 18 ns` across PVT | `t_pd ≤ 12 ns`; `t_r`, `t_f ≤ 10 ns` |
| `VDDH` / `VDDL` UVLO behavior | Output actively held low whenever `VDDH` or `VDDL` is below UVLO release; hysteresis ≥ 120 mV | — |
| Static quiescent current (`IN = 0`, 27 °C) | ≤ 60 µA on `VDDH`, ≤ 10 µA on `VDDL` | ≤ 30 µA on `VDDH` |
| Latchup & electromigration signoff | Double guard rings around HV output buffers; DRC/LVS clean and peak/RMS metal current within SG13G2 rules | — |
| Macro area | ≤ 0.060 mm² | ≤ 0.035 mm² |

Issue #1 takes this target spec through review. A separate EE reviewer and a
separate market reviewer, neither the author of the PR or of the design, read
centrally pinned instructions and record their reviews against the PR's current
head; once every review that applies approves that head, the PR merges without
prior operator sign-off (the operator holds a 24-hour post-merge veto, and
nothing posts `2am/ratification` here). The review instructions are not stored
in this repo, and a new push to the PR starts the reviews over.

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
