# sg13g2-gate-driver — target specification

**Status: RATIFIED (partial)** — takes effect on merge after the EE and market
reviewers both approve the PR's current head. See the
[ratification rules](../CLAUDE.md).

| Rows | Status on merge | Evidence gap |
|---|---|---|
| SUP.1, SUP.4, SUP.6–SUP.7, the §1 internal-rail requirements, SOA.1 at its stated polarities, temperatures and gate lengths | **RATIFIED** | — |
| SUP.2–SUP.3, UVL.1–UVL.7, SOA.2–SOA.3, SOA.9, the §1 transient ceiling and the §2 verification grid | **proposed** | G1 |
| SOA.4–SOA.5 | **proposed** | G2 |
| EM.1–EM.2 | **proposed** | G3 |
| UVL.8–UVL.11, DRV.1–DRV.2, DT.1, ST.1–ST.2 | **proposed** | G4 |
| SOA.6–SOA.8, LT.1 | **proposed** | G5 |
| TIM.1–TIM.4, IQ.1–IQ.2, AREA.1 | **proposed** | G6 |
| IN.1–IN.2 | **proposed** | G7 |
| SUP.5 load interval | **proposed** | G8 |

The ratified supply, frequency and package conditions specify what the
application provides. The `IN` acceptance and power-off tolerance ratings
(IN.1–IN.2) remain proposed. SOA.1 constrains the design at the published device
conditions. Use proposed bounds and their stretch values as design targets.
Timing and quiescent current depend on the G1 supply points and verification
grid. Area also depends on drive
sizing, metal and via requirements, and guard-ring geometry. G6 calls for
checking those bounds again if their inputs change.

On a rising threshold ramp, leaving the 0.20 V clamp defines release. Grade
early or incomplete release against the proposed UVL.1/UVL.4 threshold bands
and completion deadline. UVL.8 checks the clamp independently when a
rail is held at zero, and applies after UVL.10 on a falling crossing.
The evidence required for each gap is in [DR-0001 §5](decision-records/DR-0001-target-spec.md#5-evidence-needed-for-ratification).
Gate-driver simulations and measurements are pending.

## 1. Function, ports and rated conditions

This single-channel, non-inverting low-side driver accepts 1.2 V PWM and drives
a 3.0 V class CMOS output, with UVLO on both rails. The intended loads are
power MOSFETs characterized for low-voltage gate drive, such as devices with
`RDS(on)` specified at `VGS` = 1.8 V. Check the actual gate load and FET
voltage limits in the application.

| Port | Meaning |
|---|---|
| `VDDH` | driver supply, referenced to `GND` |
| `VDDL` | 1.2 V logic supply |
| `GND` | shared return for logic, output stage and substrate |
| `IN` | 1.2 V logic input, rated by IN.1–IN.2 |
| `OUT` | gate-drive output |

| ID | Input rating (proposed, G7) | Requirement |
|---|---|---|
| IN.1 | Powered input levels | with `VDDL` within SUP.1, recognize 0 to `VIL` = 0.3 `VDDL` as low and `VIH` = 0.7 `VDDL` to 1.32 V as high, meeting §5. This includes 1.32 V at `VDDL` = 1.08 V |
| IN.2 | Power-off tolerance | 0 to 1.32 V with `VDDL` = 0 V, including a sustained high. Meet §5 and the pulsed and continuous injection limits to be qualified under G7, and the §3 backfeed limits |

These are design requirements and stimulus levels. No receiver circuit or
current-path evidence supports them as ratings yet, so an application must not
rely on over-rail or power-off tolerance.

| ID | Rating | Min | Nom | Max |
|---|---|---|---|---|
| SUP.1 | `VDDL` (1.2 V ± 10 %) | 1.08 V | 1.20 V | 1.32 V |
| SUP.2 | `VDDH` (3.0 V ± 5 %) across the external supply and return pins, **including** DC error, ripple and load transients | 2.85 V | 3.00 V | 3.15 V |
| SUP.3 | Junction temperature | −40 °C | 27 °C | 125 °C |
| SUP.4 | Switching frequency | 0 | — | 1 MHz |
| SUP.5 | Rated switching load `C_LOAD`, `OUT` to `GND` (proposed, G8) | 0.8 nF | 1.0 nF (reference) | 1.5 nF |
| SUP.6 | Series inductance in each of `OUT`, `VDDH`, `GND` | 0 | — | 2 nH |
| SUP.7 | Board decoupling on `VDDH` to `GND` | 100 nF, ESL ≤ 1 nH | — | — |

The proposed switching and ringing rating covers 0.8 to 1.5 nF. Timing, drive
and static bounds are stated at the 1.0 nF reference load; §2 says what is
graded at the interval ends. Loads outside the interval, including an open
output during switching, require separate characterization. The open-output test in §4 applies to static
current. The integrator owns HBM and CDM protection and qualification at the
pad ring.

Measure the input levels and `VDDL` relative to the macro's `GND`. A
board-referenced controller must allow enough margin for shared-return bounce
to keep `IN` within its pin limits.

The design uses the external `VDDH` rail within SUP.2, which excludes a 3.3 V
supply. A design that adds an internal regulated or clamped rail must first
amend this spec with its range and ceiling.

**Transient ceiling.** At the device terminals, every sample must satisfy §5,
including `|VGS|` ≤ 3.30 V on every `sg13_hv` device. That leaves 150 mV above
`VDDH` maximum for bounce and ringing. `OUT` must stay within
−0.15 V … `VDDH`(t) + 0.15 V and never above 3.30 V.

**Loaded pin extrema.** The limits an integrator may assume once the rows
behind them are ratified. Each circuit record must publish the measured minimum
and maximum of every pin beside these, over the SUP.5 interval and the
named-FET bench of §2.

| Pin, relative to `GND` | Minimum | Maximum | From | Measured |
|---|---|---|---|---|
| `OUT` | −0.15 V | `VDDH`(t) + 0.15 V, never above 3.30 V | §1 ceiling (G1) | not yet measured |
| `IN` (applied by the application) | 0 V | 1.32 V | IN.1–IN.2 (G7) | not yet measured |
| `VDDH` (applied) | 2.85 V | 3.15 V | SUP.2 (G1) | not yet measured |
| `VDDL` (applied) | 1.08 V | 1.32 V | SUP.1 | not yet measured |

The `VDDH` and `VDDL` rows describe powered operation; §3 covers ramps and
absent rails.

## 2. Verification conditions

**Working grid P45 (G1):** process {`tt`, `ff`, `ss`, `fs`, `sf`} (the `mos_*`
sections of both the LV and HV libraries) × temperature {−40, 27, 125} °C ×
supply point {LL: `VDDH` 2.85 V, `VDDL` 1.08 V; NOM: 3.00 V, 1.20 V;
HH: 3.15 V, 1.32 V}.
**Cross points:** (2.85 V, 1.32 V) and (3.15 V, 1.08 V) at all five process
corners and three temperatures (30 points). **P75** = P45 + cross points.
Resistor and capacitor model corners, where the design uses such devices, are
run at their min and max with `tt` MOS over the three temperatures and the three
P45 supply points.

**Mismatch Monte Carlo (MC):** rows marked MC use 200 runs at each P45 point
in addition to the row's deterministic grid. Record the seeds and compare
with a mismatch-off run at each point. Plan 9 000 mismatch runs per stimulus
configuration (45 points × 200 runs), reusing the seeds where both input
swings are required. Every sample must pass. Record the device families
varied by the models and any families without mismatch coverage.

**Switching stimulus:** at every point run both full swing (`IN` 0 ↔ `VDDL`)
and logic-limit swing (`IN` 0.3 `VDDL` ↔ 0.7 `VDDL`). Grade each run against
the applicable rows, including timing and shoot-through. Both swings use 1 ns
edges, 1 MHz, 50 % duty and the SUP.5 load with zero added series resistance.
Use a maximum time step of 100 ps and measure on the third cycle or later.
Run with inductance 0 and with 2 nH in all three SUP.6 paths, with 100 nF
board decoupling and 1 nH ESL in the latter. Measure `VDDH`(t) and the
output excursion at the macro relative to on-die `GND`.

**Load interval (SUP.5, G8):** repeat the switching and ringing runs above,
with the §5 single-lead and combined-lead setups, at `C_LOAD` = 0.8 nF and
1.5 nF over P75. Grade TIM.4, DT.1, ST.1, ST.2, every §5 row and the §1 output
excursion at both ends. Run the §3 assertion delay stimulus at 1.5 nF and grade
UVL.8 and UVL.10. Record TIM.1–TIM.3 and peak currents at both ends; their
bounds apply at 1.0 nF.

**Named-FET bench (SUP.5, G8):** replace `C_LOAD` with the TI CSD13202Q2,
a 12 V N-channel FET with `RDS(on)` specified at `VGS` = 2.5 V
([datasheet SLPS313A](https://www.ti.com/lit/ds/symlink/csd13202q2.pdf),
PDF SHA-256 `a697353ef6ef980c8d5b70aac79b070537bf14fdbd9145e81a8b6529355094db`).
Source to `GND`; drain through a 1.2 Ω resistor to an ideal 6 V source, about
5 A when on. Pin the manufacturer's model by hash. Run both input swings over
P75 with the §5 inductance setups. Grade TIM.4 at the gate pin, every §5 row
and the §1 output excursion. Record gate and drain waveforms through both
edges, delays, edge times, peak gate currents and the ringing extrema. The
datasheet gives `Qg` = 5.1 nC typical and 6.6 nC maximum at 4.5 V. The charge at
3.0 V is read from no table: a hand estimate of 3.4 nC (about 1.1 nF
equivalent, 1.5 nF at the maximum ratio) places the FET inside SUP.5. The
record must report the charge the bench measures.

**Input rating checks (IN.1, G7):** the switching swings above peak at `VDDL`
and 0.7 `VDDL`, so they do not exercise an input above its rail. Also run `IN`
0 ↔ 1.32 V over P75, which includes 1.32 V at `VDDL` = 1.08 V. `OUT` must
follow `IN` to the TIM.4 levels, and every §5 check applies. The receiver bench
must pin its netlist and model revision.

A missing or unevaluable measurement is a failure.

## 3. UVLO

| ID | Parameter | Bound | Over |
|---|---|---|---|
| UVL.1 | `VDDH` rising release `V_HR` | 2.40 … 2.70 V | P45 and MC |
| UVL.2 | `VDDH` falling assert `V_HF` | 2.20 … 2.55 V | P45 and MC |
| UVL.3 | `VDDH` hysteresis `V_HR − V_HF` | 120 … 350 mV | each point and MC sample |
| UVL.4 | `VDDL` rising release `V_LR` | 0.85 … 1.00 V | P45 and MC |
| UVL.5 | `VDDL` falling assert `V_LF` | 0.70 … 0.88 V | P45 and MC |
| UVL.6 | `VDDL` hysteresis `V_LR − V_LF` | 120 … 250 mV | each point and MC sample |
| UVL.7 | Low-line release margin | `VDDH` = 2.85 V releases (≥ 150 mV above `V_HR` max); `VDDL` = 1.08 V releases (≥ 80 mV above `V_LR` max); `OUT` then follows both §2 input swings | P75 and MC |
| UVL.8 | Output low under UVLO | `V(OUT)` ≤ 0.20 V at every sample while either rail is undervoltage, for any allowed `IN`; after a falling crossing, from the end of the UVL.10 window | ramps and sequences below |
| UVL.9 | Active hold strength | with `VDDH` ≥ 1.8 V and either rail undervoltage, 5 mA forced into `OUT` gives `V(OUT)` ≤ 0.20 V | P45, DC |
| UVL.10 | Assertion delay | ≤ 500 ns from the rail crossing the measured falling threshold to `V(OUT)` ≤ 0.20 V | P45 |
| UVL.11 | Release delay | `OUT` follows `IN` within 10 µs of both rails reaching their supply-point values | P45 |

**Independent grading (UVL.8–UVL.11).** Report each case separately; a pass
in one does not stand in for another. Apply UVL.8, UVL.10 and UVL.11 to each
rail order in the matrix below, with each rail as the first and as the later
one. Run the assertion delay stimulus on `VDDH` and on `VDDL` separately.
UVL.9 forces its 5 mA in each of these states, with `IN` low and high where
`VDDL` is present and low and 1.32 V where it is 0 V: `VDDL` = 0 V and 0.65 V
with `VDDH` at 1.8 V and at each supply point; `VDDH` = 1.8 V and 2.15 V with
`VDDL` at each supply point; `VDDH` = 1.8 V with `VDDL` = 0 V.

**Definitions.** A rail is *undervoltage* from power-off until it first reaches
its measured rising threshold, and again from the time it falls through its
measured falling threshold until it next reaches the rising one. Ramp the
swept rail from 0 to its supply-point value and back to 0 at 1 V/ms. Hold the
other rail at its supply-point value. Run once with `IN` at `VDDL`(t) and once
at 0.7 `VDDL`(t). Grade each trace separately.
`V_HR`/`V_LR` is the swept rail at the **release event**: the first sample of
the rising ramp with `V(OUT)` > 0.20 V. `V_HF`/`V_LF` is the swept rail at the
**assertion event**: the first sample of the falling ramp with `V(OUT)` <
0.5 `VDDH`(t). Later output transitions do not move it. From the end of the
UVL.10 window, UVL.8 applies until a release event on a later rising ramp.
Below `VDDH` = 1.8 V, UVL.8 applies with `C_LOAD` as the only external load.

**Release completion** (part of UVL.1 and UVL.4, both rails). Within 10 µs of
the release event `V(OUT)` must reach 0.5 `VDDH`(t), and it must then stay at or
above that level until the falling ramp begins. A release that does not
complete fails, whatever its threshold.

**Bench check** (synthetic `OUT`; the unswept rail at nominal; `OUT` is 0 V
where not stated). The last two rows continue from a release onto the falling
ramp:

| Swept rail | `OUT` trace | Result |
|---|---|---|
| `VDDL` | from `VDDL` = 0.95 V, rises linearly 0 → 3.00 V in 10 ns and stays | pass: `V_LR` = 0.95 V |
| `VDDL` | at `VDDL` = 0.60 V, a 10 ns pulse to 0.50 V | fail: `V_LR` out of band, no completion |
| `VDDH` | from `VDDH` = 2.55 V, rises linearly in 10 ns to `VDDH`(t) and follows it | pass: `V_HR` = 2.55 V |
| `VDDH` | at `VDDH` = 1.50 V, a 10 ns pulse to 0.50 V | fail: `V_HR` out of band, no completion |
| `VDDL` | releases to 3.00 V at `VDDL` = 0.98 V; falling: to 0 V at 0.850 V, back to 3.00 V at 0.820 V, to 0 V at 0.800 V | fail UVL.8: `V_LF` = 0.850 V, output high after the assertion window |
| `VDDH` | releases to `VDDH`(t) at `VDDH` = 2.55 V; falling: to 0 V at 2.40 V, back to `VDDH`(t) at 2.37 V, to 0 V at 2.34 V | fail UVL.8: `V_HF` = 2.40 V, output high after the assertion window |

**Tracking after release:** once both rails reach the supply point, check
low and high output levels against TIM.4 while alternating `IN` at each of
the two swings in §2. Grade UVL.7 and UVL.11 on both swings, at their specified
grids. For UVL.11, observe both levels within 10 µs after the later rail
reaches its supply-point value.

**Assertion delay stimulus:** after release, step one rail at 1 V/µs from its
supply-point value to 0.3 V below the measured falling threshold. Run with
each high input level and use the falling threshold from its matching ramp.

**Ramp and sequencing matrix** (P45; each rail 0 ↔ supply-point value at both
1 V/ms and 1 V/µs; second rail starts 100 µs after the first reaches its final
value, or first reaches zero):

| Phase | Orders | `IN` |
|---|---|---|
| Startup | `VDDH` first; `VDDL` first; together | each low and high level defined in §2, tracking `VDDL`(t); toggle at each swing (1 V/µs ramps only) |
| Shutdown | `VDDH` falls first; `VDDL` falls first; together | as above |
| Logic rail absent (IN.2) | `VDDH` cycles with `VDDL` = 0 V | low; driven 0 ↔ 1.32 V at 1 MHz; held at 1.32 V throughout |
| Driver rail absent | `VDDL` cycles with `VDDH` = 0 V | low; driven 0 ↔ 1.32 V at 1 MHz |

**Rail-absent conditions.** Drive `IN` from an ideal voltage source with no
series resistance and 1 ns edges for the toggling run. Hold the absent rail
at 0 V with an ideal source. Apply UVL.8 and every §5 check.

For IN.2, record the instantaneous current into `IN` and out of the macro
into the `VDDL` source. Grade both transient waveforms against the sourced
limits for pulsed current and duration. In the sustained-high run, hold `IN`
at 1.32 V through the `VDDH` ramps and dwell at both 0 V and the supply-point
`VDDH` until the currents settle. Compare both settled currents with their
sourced continuous limits (G7). Exceeding either continuous limit fails IN.2
even when the toggling run meets the pulsed limits. The ideal `VDDL` source
can absorb clamp current while holding the rail at 0 V, so also grade the
currents when all voltage checks pass.

**Backfeed limits (IN.2, proposed, G7).** These apply over P45 at every
rail-absent run above, including the ramps of the powered rail. Currents are
magnitudes.

| Current | Sustained (settled) | Pulse peak | Time above the sustained limit, per `IN` edge |
|---|---|---|---|
| into or out of `IN`, with `VDDL` = 0 V or `VDDH` = 0 V | ≤ 5 µA | ≤ 1 mA | ≤ 5 ns for an `IN` edge |
| out of the macro into the absent `VDDL` source | ≤ 5 µA | ≤ 1 mA | ≤ 5 ns for an `IN` edge |
| out of the macro into the absent `VDDH` source | ≤ 5 µA | ≤ 1 mA | ≤ 5 ns for an `IN` edge |

No `IN` edge occurs during a held-level ramp, so the sustained limit applies
throughout that ramp. These are design
targets set here, not foundry ratings. The sourced injection limits that G7
requires apply as well, and the tighter limit governs. A source driving `OUT`
while `VDDH` is absent is not rated.

## 4. Drive, timing and static rows

| ID | Parameter | Bound | Stretch | Over |
|---|---|---|---|---|
| DRV.1 | Peak source current | ≥ 150 mA | ≥ 300 mA | 27 °C: five corners × LL/NOM/HH |
| DRV.2 | Peak sink current | ≥ 200 mA | ≥ 300 mA | as DRV.1 |
| TIM.1 | Propagation delay, rising and falling | ≤ 20 ns | ≤ 12 ns | P75 |
| TIM.2 | Rise time 10–90 % | ≤ 18 ns | ≤ 10 ns | P75 |
| TIM.3 | Fall time 90–10 % | ≤ 18 ns | ≤ 10 ns | P75 |
| TIM.4 | Output swing | settles to ≥ `VDDH` − 50 mV during each high half-cycle and ≤ 50 mV during each low half-cycle | — | P75 |
| DT.1 | Break-before-make dead-time, each edge | 0.5 … 5 ns | — | P75 and MC |
| ST.1 | Shoot-through charge per edge | ≤ 0.15 nC | ≤ 0.05 nC | P75 and MC |
| ST.2 | Shoot-through peak current | ≤ 50 mA | — | P75 and MC |
| IQ.1 | Static `VDDH` current, `IN` = 0 and `IN` = `VDDL` | ≤ 60 µA | ≤ 30 µA | 27 °C: five corners × LL/NOM/HH |
| IQ.2 | Static `VDDL` current, both `IN` states | ≤ 10 µA | — | as IQ.1 |
| LT.1 | Latch-up protection | continuous P+ and N-well guard rings around each HV output device, tied to `GND` and `VDDH` respectively. Maximum active-to-well-tie spacing 20 µm (LU.a, LU.b). Apply the layout and injection checks below | — | DRC-clean, LVS-matched GDS and G5 injection evidence |
| AREA.1 | Macro bounding-box area, guard rings, power metal and on-die decoupling included; pads and sealring excluded. Publish the box width × height in µm and the pin edge positions | ≤ 0.060 mm² | ≤ 0.035 mm² | DRC-clean, LVS-matched layout |

**How each is measured** (switching stimulus of §2):

- *Ratification evidence:* DRV.1–DRV.2 and TIM.1–TIM.3 stay proposed until a
  record shows, at `VDDH` = 3.00 V as well as over each row's stated grid,
  both peak currents (source and sink), both propagation delays and both edges.
- *Drive rows:* TIM.2 and TIM.3 are the binding drive requirements. DRV.1 and
  DRV.2 are floors, and meeting them alone does not meet the edge rows.
- *Peak current:* maximum magnitude of the current in a 0 V source in series
  with `C_LOAD`, positive for source, negative for sink, inductance 0.
  Ringing runs report it but do not grade it.
- *Propagation delay:* from `IN` crossing 0.5 `VDDL` (the midpoint of either
  swing) to the first following `OUT` crossing of 0.5 `VDDH` in the same
  direction, before the next input edge.
- *Edge times:* first 10 % to first following 90 % of `VDDH` (rise), and 90 %
  to 10 % (fall).
- *Dead-time:* between the two output devices' `|VGS|`, from the turning-off
  device falling through 0.40 V to the turning-on device rising through 0.40 V.
  A negative value is overlap and fails.
- *Shoot-through:* measure with 0 V sources in the two output-device source
  leads, inductance 0. For a rising `IN` edge use current leaving the NMOS
  source to `GND`; for a falling edge use current entering the PMOS source
  from `VDDH`. Include capacitive current. For both ST.1 and ST.2 use the
  full interval from the `IN` crossing of 0.5 `VDDL` up to but excluding the
  next opposite crossing (500 ns under §2). Integrate the positive part of
  the current for ST.1 and take its maximum for ST.2. This covers the delay,
  transition and settling required by TIM.4 at every P75 point and MC sample.
  A trace that ends before the next crossing fails.

  **Bench check:** with zero current elsewhere, a 60 mA pulse from 21 to
  24 ns after either input crossing must fail both rows (0.18 nC, 60 mA).
- *Static current:* mean over the last 1 µs after at least 10 µs settling,
  `OUT` open, UVLO released. Values at −40 and 125 °C are recorded, not graded.

**Logic-limit bench check:** use LL (`VDDL` = 1.08 V, `VDDH` = 2.85 V) and a
synthetic `OUT` that ramps between 0 and 2.85 V from 5 to 15 ns after each
full-swing input crossing, then holds. This passes TIM.1 (10 ns) and TIM.4.
On the logic-limit run, keep `OUT` at 0 V through the 0.756 V input high in
one trace and at 2.85 V through the 0.324 V input low in a second trace.
Each trace must fail TIM.1 (missing output crossing) and TIM.4 (wrong settled
level).

**LT.1 layout check.** Apply SG13G2 Layout Rules rev. 0.4, §7.2.1, to the
output pair and its boundary with the internal circuitry. Under §7.2.2,
measure the worst distance from any part of P+ active in an N-well to an N+
tie in that well (LU.a). Repeat for N+ active in a P-well to a P+ tie in
that well (LU.b). Both maxima must be ≤ 20 µm. Check the 6 µm maximum
tie extension beyond contact where LU.c, LU.c1, LU.d or LU.d1 applies, and ring
connectivity. Record dimensions from the GDS or an explicitly enabled
latch-up rule check. Ordinary DRC leaves these checks off by default.
[IHP layout rules, pp. 67–68](https://github.com/IHP-GmbH/IHP-Open-PDK/blob/v0.3.0/ihp-sg13g2/libs.doc/doc/SG13G2_os_layout_rules.pdf#page=68)

For example, a continuous ring providing the only matching tie 50 µm from
part of an output diffusion fails the 20 µm check even with clean LVS. At
20 µm that distance passes. LT.1 still needs the ring dimensions and the
SOA.7 injection evidence in G5 before it can be ratified.

## 5. Device stress (SOA)

Source: [IHP SG13G2 Process Specification rev. 1.2, PDK v0.3.0](https://github.com/IHP-GmbH/IHP-Open-PDK/blob/v0.3.0/ihp-sg13g2/libs.doc/doc/SG13G2_os_process_spec.pdf) (PDF SHA-256
`974d505886ee62932a50c52c22fbc290db4a70d8a7ce129c0ca8d7934aee160e`).

**Geometry required for the published HV gate limit:** every `sg13_hv` NMOS
(including isolated) has `L` ≥ 0.6 µm and every `sg13_hv` PMOS `L` ≥ 0.5 µm.
LV devices use `L` ≥ 0.13 µm.

Basis codes: **P** published operating limit, **D** derived here (DR-0001 §4),
**G** gap for EE resolution. Use `VGS` = `V(G)` − `V(S)`. IHP prints positive
maximum values for NMOS and PMOS. SOA.1 applies those values in the usual
gate-drive direction: nonnegative `VGS` for NMOS (including isolated NMOS)
and nonpositive `VGS` for PMOS. The cited sections give no separate
qualification for the reverse direction (SOA.9). Other terminal-pair limits
are magnitudes in the stated bias condition. These checks also apply when a
listed MOSFET is connected as a capacitor.

| ID | Pair | `sg13_lv` | `sg13_hv` | Basis |
|---|---|---|---|---|
| SOA.1 | `VGS` in the usual gate-drive direction | NMOS 0 to +1.65 V, PMOS −1.65 to 0 V (§§2.1–2.3, at 125 °C) | NMOS 0 to +3.30 V, PMOS −3.30 to 0 V (§§2.4–2.6, at 27 °C, `L` as above) | P: maxima at the stated conditions, with signs assigned as above |
| SOA.2 | `VGS` in the usual gate-drive direction at temperatures in SUP.3 outside SOA.1's stated condition | same signed bounds as SOA.1 | same signed bounds as SOA.1 | D, G1: temperature extrapolation |
| SOA.3 | `VGD`, `VGB` | ≤ 1.65 V | ≤ 3.30 V | D, G1: same oxide as `VGS` |
| SOA.4 | `VDS`, device off at zero bias (abs(`VGS`) and abs(`VBS`) ≤ 10 mV) | ≤ 1.65 V | ≤ 3.30 V | D, G2: minimum breakdown 2.0 V (LV NMOS), 2.2 V (LV PMOS), 5.3 V (HV NMOS and PMOS), 5.2 V (isolated HV NMOS); characterization only, at `VGS` = `VBS` = 0 (A.f1, A.f2) |
| SOA.5 | `VDS`, every other bias (conducting, hot carrier, or off with gate or body bias) | ≤ 1.65 V | ≤ 3.30 V working limit | **G:** no published limit |
| SOA.6 | `VSB`, `VDB` reverse | ≤ 1.65 V | ≤ 3.30 V | **G:** junction breakdown ±12 V typical only (A.f3) |
| SOA.7 | `VSB`, `VDB` forward | ≤ 0.30 V | ≤ 0.30 V | **G:** no injection-current limit |
| SOA.8 | Isolated-device n-well to p-well and to substrate | ≤ 3.30 V reverse, ≤ 0.30 V forward | same | **G:** no published limit |
| SOA.9 | Reverse `VGS` (`VGS` < 0 for NMOS, `VGS` > 0 for PMOS), throughout SUP.3 | magnitude ≤ 1.65 V | magnitude ≤ 3.30 V | D, G1: proposed engineering screen using the usual-direction magnitudes |

**Model warnings.** The v0.3.0 PSP103 cards set `VGS_MAX`, `VGD_MAX`,
`VGB_MAX` and `VDS_MAX` to 3.0 V for HV and 1.6 V for LV. Both families
use 1.6 V for `VDB_MAX` and `VSB_MAX`. The libraries default to `SWSOA=0`.
Record the setting, flag sampled terminal peaks above these thresholds and
retain any model warnings with their instance, pair and operating point.
Grade the stress rows independently of the warnings. On a 0.6 µm HV NMOS at
27 °C, `VGS` = +3.15 V exceeds the model threshold and meets SOA.1, while
+3.31 V fails SOA.1 even if the model is silent. At −3.15 V, grade that
device's gate-source voltage under the proposed SOA.9 screen, which it meets.
[HV card](https://github.com/IHP-GmbH/IHP-Open-PDK/blob/v0.3.0/ihp-sg13g2/libs.tech/ngspice/models/sg13g2_moshv_parm.lib#L189-L191) · [LV card](https://github.com/IHP-GmbH/IHP-Open-PDK/blob/v0.3.0/ihp-sg13g2/libs.tech/ngspice/models/sg13g2_moslv_parm.lib#L185-L187) · [PSP103 warning probe](https://github.com/2AMLogic/sg13g2-charge-pump/blob/47f4b74834d291d5afa2c8001988451e6e9ff6fe/spec/decision-records/DR-0002-stress-limits.md#model-warning-thresholds)

**Checks.** Evaluate every applicable SOA row on every device at every time
sample, including samples during startup initial conditions. Use signed
`VGS` to select SOA.1, SOA.2 or SOA.9. Name the device and pair of each worst
value and record its sign. List level shifters and output buffers explicitly
in the record. Run:

1. **Switching and ringing:** run §2 at P75 with both input swings. In
   addition to the §2 inductance setups, run with 2 nH separately in each of
   `OUT`, `VDDH` and `GND` (0 nH in the other paths) and 1 nH in all three.
   Use the same load and the §2 board decoupling in every inductive run.
   Check the §1 output excursion bounds in every switching run.
2. **Sequencing:** the whole §3 matrix and the threshold ramps for each rail
   and each high input level, at P45.

## 6. Current density (electromigration)

Published: maximum current densities for an 11-year, 105 °C basis (§2.15,
Appendix A.v). No peak, RMS or pulsed rule and no 125 °C value is published.

| ID | Rule (**G**, derived) |
|---|---|
| EM.1 | `I_RMS` in every conductor and cut ≤ 0.5 × the §2.15 value |
| EM.2 | `I_peak` (absolute) in every conductor and cut ≤ 1.0 × the §2.15 value |

| Layer | §2.15 value | Layer | §2.15 value |
|---|---|---|---|
| Metal1 | 0.36 mA (w 0.16–0.36 µm), 1 mA/µm above | contact | 0.3 mA each |
| Metal2–5 | 0.6 mA (w 0.2–0.3 µm), 2 mA/µm above | Via1–Via4 | 0.4 mA each |
| TopMetal1 | 15 mA/µm | TopVia1 | 1.4 mA each |
| TopMetal2 | 16 mA/µm | TopVia2 | 10 mA each |

Poly resistors: `rppd` 1.2 mA/µm, `rhigh` 0.6 mA/µm (§§2.8–2.9), under the
same two factors.

**Check.** Assumed life: 11 years continuous at 125 °C junction, switching at
1 MHz, 50 % duty, the SUP.5 maximum load of 1.5 nF, 100 % of the time. `I_RMS` is taken over one full
period and `I_peak` over the same period, from the P75 switching runs
(inductance 0 and 2 nH) at 0.8, 1.0 and 1.5 nF, worst point. Each shared conductor carries the sum of
its branches. Current is assigned to drawn widths and cut counts from the
layout with the split between parallel paths stated; no uniform sharing is
assumed without extraction or a geometric argument. RMS bounds the average, so
unidirectional current is covered.
