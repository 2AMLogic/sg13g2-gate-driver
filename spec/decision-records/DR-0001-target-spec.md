# DR-0001: target specification

**Status: RATIFIED (partial)** — applies to the rows marked in the spec's
status table. The rows that depend on gaps G1–G8 (§5) remain proposed.
Ratification takes effect on merge after the EE and market reviewers both
approve the PR's current head.

This spec change for issue #1 follows the [ratification rules](../../CLAUDE.md).
See the [target specification](../target-spec.md).

Feasibility estimates for the SG13G2 design are hand calculations.

## 1. Context

The README draft left the `VDDH` range and both UVLO windows open. The limiting
fact is the IHP process specification: `sg13_hv` `VGS` ≤ 3.3 V is labelled
"Maximum", stated at 27 °C, for gates longer than the minimum drawn length.
An unregulated driver puts its rail, plus bounce, across a gate oxide.

## 2. Supply window

| Option | Range | Headroom to 3.30 V at max | Cost |
|---|---|---|---|
| 3.3 V ± 10 % | 2.97–3.63 V | −330 mV | violates the process limit |
| 3.0 V ± 10 % | 2.70–3.30 V | 0 mV | no room for any overshoot |
| **3.0 V ± 5 % (chosen, proposed under G1)** | 2.85–3.15 V | 150 mV | needs a tighter supply |
| 2.9 V ± 5 % | 2.755–3.045 V | 255 mV | unusual rail, less drive and less UVLO room |
| external 3.3 V with internal regulated gate rail | set by regulator | set by internal rail | regulator quiescent current, area and transient response need a separate budget |

The chosen window excludes a 3.3 V supply. The application must hold the
driver rail within ±5 % including ripple and transients, keep each specified
path at or below 2 nH and provide the SUP.7 board decoupling. A regulated
version would need a separate decision record with a regulator, supply
transient and area budget.

At the proposed high line the device-terminal budget is 3.30 − 3.15 = 0.15 V,
or 4.5 % of the working ceiling. The 2 nH assumption represents a short package lead.
For initial sizing, allow 40 mV each for the `OUT`, `VDDH` and `GND` leads
and 30 mV for residual local ripple and ringing. The allocations add to
150 mV even if all three lead drops add in the adverse direction. Include
board-capacitor ripple and ESL at the external supply pins in SUP.2.

At 2 nH, 40 mV allows 20 mA/ns in that lead (`V = L di/dt`). A 300 mA
change in 3 ns produces 200 mV on one lead alone. Reaching 300 mA from zero
within its 40 mV share takes at least 15 ns. As a sizing check, a triangular
load current rising and falling at 20 mA/ns delivers 3.15 nC in 25.1 ns,
peaks at 251 mA and crosses 10–90 % charge in 13.9 ns. That ideal edge fits
the 18 ns target but misses the 10 ns stretch. The 300 mA goal is measured
with zero lead inductance. Claim either stretch only with waveforms at its
specified loads and inductances.

A 1.0 nF load at 3.15 V takes 3.15 nC per rising edge. A reservoir supplying
that entire charge within a
150 mV droop budget would require 21 nF, or 350 fF/µm² if spread over the
entire AREA.1 macro. A regulated option would have to account for how much
charge the regulator can deliver during the edge and allocate the remaining
droop and area.

Size gate slew and any on-die series resistance against the `OUT` allocation,
DRV and TIM together. Local on-die decoupling can reduce supply and return
lead slew. Budget its droop (`ΔQ_local / C_local`) and residual ringing
within the remaining 30 mV. Measure the charge it supplies in the transient
and count its area in AREA.1. Check actual terminal voltages with the SUP.7
board decoupler in the spec §5 single-lead and combined-lead runs. The
allocations are sizing estimates. The §1 excursion and §5 terminal limits
grade the design over the SUP.5 interval. A lighter load reduces damping
at the same driver resistance and lead inductance, so the 0.8 nF end is the
harder ringing case. The 1.5 nF end sets the current for EM.

## 3. UVLO windows

- `V_HR` max 2.70 V sits 150 mV under the 2.85 V low line. The 2.40–2.70 V
  band is about ±6 %, which favors a temperature-stable reference
  (`sg13g2-bandgap` or a `Vbe`-based comparator). In the
  [GF180 sibling's PVT simulations](https://github.com/2AMLogic/gf180-gate-driver/blob/24273b4601f558deb7790342b4d0d69bfa498112/spec/decision-records/0018-uvlo-comparator-pvt-measurement.md#finding-2--a-genuine-false-trip-risk-at-one-corner-not-just-a-wider-band),
  the MOS-threshold reference released at up to 5.115 V against a 4.50 V
  low line. The divider amplified process and temperature variation in the
  reference by roughly 5×. Size the reference and divider together and verify
  the release margin at low line.
- `V_HF` min 2.20 V keeps the output stage with well over a volt of overdrive
  (HV thresholds are about 0.7 V) whenever it is allowed to switch.
- `V_LR` max 1.00 V sits 80 mV under 1.08 V. The `VDDL` band is tight (about
  ±8 %) and is the harder of the two.
- Hysteresis keeps the draft's ≥ 120 mV on both rails. Upper limits bound the
  falling threshold.
- `V(OUT)` ≤ 0.20 V follows the sibling specs and stays below a power-FET
  threshold. UVL.9's 5 mA makes "actively held" measurable (≤ 40 Ω). Below
  `VDDH` = 1.8 V no active strength is promised; an application needing it adds
  an external pull-down.
- Design risk for the low line: a level shifter whose 1.2 V driven HV NMOS has
  a threshold near 0.7 V is weak at 1.08 V, slow corner, −40 °C. It affects
  TIM.1 and UVL.7.

## 4. Stress limits and what is derived

- Published maxima: LV `VGS` 1.65 V (125 °C) and HV `VGS` 3.3 V (27 °C,
  `L` ≥ 0.6 µm for NMOS including isolated NMOS, ≥ 0.5 µm for PMOS). SOA.1
  assigns those magnitudes to the usual drive polarity, positive for NMOS
  and negative for PMOS. IHP gives the maxima as positive numbers for both
  and provides no separate reverse-polarity limit in the cited sections.
  The HV length condition is a design rule even though the models allow
  shorter gates.
- Reverse `VGS` (SOA.9): use the same magnitudes as engineering screens
  until G1 establishes reverse-bias limits for the relevant temperatures,
  bias durations and duty cycles.
- `VGD`, `VGB`: same dielectric, so the same magnitude.
- `VDS` off: held to the same magnitude as the family's gate limit. This is a
  chosen rail-class bound; drain breakdown is a different mechanism. The margin
  to minimum breakdown is 17.5 % for LV (1.65 of 2.0 V) and about 36 % for HV
  (3.30 of 5.2 V). Breakdown is a measurement at a set leakage current, not a
  rating.
- The breakdown tests (A.f1, A.f2) use `VGS` = `VBS` = 0, so the off-state row
  covers only that bias, with 10 mV of numerical tolerance. An LV NMOS
  threshold can be as low as 0.16 V (§2.1), so a wider gate window would call a
  conducting device off. Every other bias is checked under SOA.5 (G2), at the
  same magnitude.
- Junctions: reverse held to the rail class; forward to 0.30 V. Both are working
  values (G5). A.f3 is a typical breakdown of the STI-surrounded source/drain to
  body diode, not an operating rating, and says nothing about isolation wells. A
  forward voltage cap does not bound injected current.
- LV `VGS` below 125 °C: the 125 °C value is applied; oxide wear-out is
  normally worse hot.

The SG13G2 charge pump uses the same process-spec PDF and documents its
two-polarity magnitude check as a project interpretation. Here SOA.1 covers
the usual drive polarity at the stated device conditions. The reverse-bias
screen, temperature extrapolation, other gate pairs, drain biases and
junctions remain proposed. The working numbers differ for LV `VDS`. The
charge pump screens it at 1.5 V from the model
header. This driver uses 1.65 V from the rail-class argument above.
Neither derivation establishes a drain operating lifetime. The PSP103 warning
thresholds have no stated reliability basis. Spec §5 records those flags
alongside the independently graded terminal voltages. [Charge-pump DR-0002](https://github.com/2AMLogic/sg13g2-charge-pump/blob/47f4b74834d291d5afa2c8001988451e6e9ff6fe/spec/decision-records/DR-0002-stress-limits.md)

## 5. Evidence needed for ratification

| Gap | Rows | What is missing | Working position and evidence needed |
|---|---|---|---|
| G1 | SOA.2–SOA.3, SOA.9, SUP.2–SUP.3, UVL.1–UVL.7, §1 transient ceiling, §2 verification grid | gate-to-source maxima at one temperature per family and no separate reverse-bias qualification | Qualify the LV and HV terminal limits across temperature and bias with applicable reliability data or a documented derivation. For SOA.9, establish allowable reverse `VGS` versus temperature, duration and duty cycle for NMOS and PMOS. Set the supply and temperature windows, UVLO bands, transient ceiling and grid from the qualified limits. |
| G2 | SOA.4–SOA.5 | operating `VDS` limits at zero bias and under other gate/body biases | Use the rail-class screens. Qualify them with lifetime data for the relevant drain, gate and body biases. Breakdown data and the 3.3 V characterization bias (A.b2) have different test conditions. |
| G3 | EM.1–EM.2 | 105 °C current-density data and no published peak or pulsed rule | Use 0.5 on RMS and hold peak to the DC value. Black's equation gives 0.58 from 105 to 125 °C with assumed `n` = 2 and `Ea` = 0.7 eV. Qualify the factors with applicable hot DC and pulsed-current reliability data. |
| G4 | UVL.8–UVL.11, DRV.1–DRV.2, DT.1, ST.1–ST.2 | UVLO hold and response budget, rationale for the peak-current floors, and achievable output-stage overlap | Support the budgets with circuit estimates and verify them with DC hold, rail-absent, sequencing and switching waveforms on the qualified G1 grid, including mismatch where specified. Use the G1 threshold bands and release-completion test to grade rising ramps. |
| G5 | SOA.6–SOA.8, LT.1 | junction ratings, admissible forward injection and guard-ring effectiveness in the chosen layout | Cite the applicable reverse and injection ratings over temperature. Compare worst injected current and duration with the allowed values for the actual junction areas. Justify the ring widths and contact density for that injection. Verify them, tie spacing and rail connections on the GDS per spec §4. |
| G6 | TIM.1–TIM.4, IQ.1–IQ.2, AREA.1 | performance on the qualified G1 envelope and area of a layout that meets the current and latch-up rules | Grade both input swings for timing and output swing on the qualified grid (currently P75), and both static input states for current at 27 °C across all MOS corners and supply points specified for IQ. Measure the bounding box of a DRC-clean, LVS-matched layout including the sized output stage (G4), metal and cuts (G3), rings (G5) and local decoupling. |
| G7 | IN.1–IN.2 | a receiver circuit, evidence of logic recognition and terminal stress over the claimed input range, and the power-off current paths with allowable pulsed and continuous injection | Keep the levels as design requirements and stimulus. For IN.1, run the spec §2 input rating checks on a pinned receiver netlist across P75, including 1.32 V at `VDDL` = 1.08 V. For IN.2, identify every current path from `IN` through the macro and pad ring, including clamps to `VDDL`. Cite allowable pulsed currents and durations and allowable continuous currents. Grade the §3 transient currents and the settled `IN` and absent-rail currents with `IN` held at 1.32 V. Apply §5 to the terminal voltages in each run. |
| G8 | SUP.5 | switching and ringing waveforms over the load interval and on a named low-voltage FET | 0.8–1.5 nF is a design target: it allows for load tolerance around the 1.0 nF reference and covers the hand-estimated CSD13202Q2 gate charge. Run the spec §2 load-interval and named-FET benches with a pinned vendor model, and report the measured gate charge. Whether the vendor model runs in ngspice is untested. |

G4 and G6 also require both source and sink peaks, both delays and both edges
at `VDDH` = 3.00 V. The IN.2 backfeed limits in spec §3 are targets under G7:
5 µA sustained sits below the 7.5 µA `Ioff` maximum that the market review
cites for the TI SN74AXC1T45; 1 mA and 5 ns bound the capacitive pulse of a 1 ns
edge. None of the three is derived from a foundry injection rating.

Keep these rows proposed until a later decision record cites the supporting
limits or circuit evidence and completes the applicable reviews. If the
qualified HV ceiling changes, re-derive the G1 operating limits and rebuild
the verification grid from them. Before ratifying G6, re-evaluate the timing
and current bounds and repeat their tests on the revised grid. If
drive sizing, current-density rules, guard rings or decoupling change, update
the physical implementation and remeasure AREA.1. A result on the old grid
or for the old layout cannot close the corresponding G6 row.

## 6. Draft rows: kept, changed, added

| Draft row | Result |
|---|---|
| `VDDL` 1.2 V ± 10 % | kept |
| `VDDH` 3.0–3.3 V | **revised** to 2.85–3.15 V (§2) |
| ≥ 150 / 200 mA peak at 27 °C | kept as proposed floors (G4); both edge-time rows bind independently |
| `t_pd` ≤ 20 ns, `t_r`/`t_f` ≤ 18 ns across PVT | kept |
| UVLO held low, ≥ 120 mV hysteresis | kept; bands, ramps, delays and hold test added |
| `I_Q` ≤ 60 µA / ≤ 10 µA at `IN` = 0, 27 °C | kept; **extended** to `IN` high, since a PWM driver rests in either state. Hot and cold values recorded only: the draft set no bound and there is no data to choose one |
| guard rings, DRC/LVS, EM | split into LT.1 (layout and injection evidence, G5) and EM.1/EM.2 (G3) |
| area ≤ 0.060 / 0.035 mm² | kept; the box's contents are defined. On-die decoupling counts against it |
| (none) | added DT.1, ST.1, ST.2, TIM.4, `f_sw` ≤ 1 MHz, inductance and decoupling conditions |

TIM.2 and TIM.3 require an average load-current magnitude of
`C_LOAD × 0.8 × VDDH / 18 ns` or more over the 10–90 % interval, in both
directions. At high line that is 2.52 nC / 18 ns = 140 mA in each direction,
a lower bound on the corresponding peak. The actual peaks depend on the
waveform. The symmetric edge targets give no basis for different source and
sink floors. G4 retains the draft peak floors until sizing and waveforms
support the chosen values.

The driver targets MOSFETs specified for low-voltage gate drive. As a
higher-voltage comparison, TI lists 1.3 A source and 7.6 A sink peaks for
the LM5114, specified with a 10 nF load. At 1 nF it gives typical 8 ns rise
and 3.2 ns fall times at 10 V. Its supply range starts at 4 V. This driver's proposed
150/200 mA floors apply at 27 °C and its 18 ns limits across P75, on a
2.85–3.15 V rail. [LM5114 datasheet, §§1, 7.3 and 7.6](https://www.ti.com/lit/ds/symlink/lm5114.pdf)

SUP.4, SUP.6, SUP.7 and the ramp rates are verification and application
assumptions. The new UVLO delay and output-stage overlap bounds are working
targets. UVL.10 allows 500 ns for assertion. UVL.11 and the UVL.1/UVL.4
release-completion check both use 10 µs, with different start events.

UVLO release is read where `OUT` leaves the 0.20 V low bound, so a finite
output edge is not counted as an undervoltage violation. The completion
deadline and the band on the release threshold still reject early pulses.

The [GF180 precedent](https://github.com/2AMLogic/gf180-gate-driver/blob/24273b4601f558deb7790342b4d0d69bfa498112/spec/gate-driver.md#5-protection-scope)
defers dead-time between half-bridge channels. Here the pull-up and pull-down
of a single CMOS output stage can conduct together. DT.1 sets a gate
non-overlap target. ST.1 caps charge at 0.15 nC (5 % of the nominal 3 nC load
charge), and ST.2 caps short current spikes at 50 mA. These limits represent
different constraints on the same crowbar path.

ST.1 and ST.2 use the full input half-period (500 ns) for both charge and
peak current. A 20 ns window can end at the TIM.1 deadline for the output
midpoint, before the edge finishes. The half-period includes the entire
TIM.4 settling interval and counts any later current before the next edge.

## 7. Consequences

- Testbenches (#2, #3) inherit §2–§6 of the spec.
- A result that misses a row is recorded as a miss. Rows change only by a later
  record.
