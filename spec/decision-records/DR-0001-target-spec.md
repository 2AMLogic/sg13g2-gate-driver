# DR-0001: target specification

**Status: RATIFIED (partial)** — applies to the rows marked in the spec's
status table. The rows that depend on gaps G1–G5 (§5) remain proposed.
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

The design has 150 mV for bounce and ringing at high line. A 0.3 A current
change in 3 ns through even one 2 nH lead gives 0.2 V. The 2 nH bound is a
design assumption for a short bond wire. A 1.0 nF load at 3.15 V takes
3.15 nC per rising edge. A reservoir supplying that entire charge within a
150 mV droop budget would require 21 nF, or 350 fF/µm² if spread over the
entire AREA.1 macro. A regulated option would have to account for how much
charge the regulator can deliver during the edge and allocate the remaining
droop and area.

The output stage must control slew and provide enough damping with the rated
1.0 nF and SUP.7 board decoupling. On-die series resistance is an option.
Both slew control and series resistance affect peak drive and transition
times, so size them against the DRV and TIM rows together and grade the
terminal waveforms in spec §5. The ringing check covers the 1.0 nF reference
point only. A lighter load reduces damping for a given driver resistance and
lead inductance. Any local on-die decoupling counts toward AREA.1.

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

- Published: LV `VGS` 1.65 V (125 °C); HV `VGS` 3.3 V (27 °C, `L` ≥ 0.6 µm
  NMOS, ≥ 0.5 µm PMOS). The geometry condition is made a design rule, although
  the HV models allow shorter gates (less drive per µm results).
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

## 5. Evidence needed for ratification

| Gap | Rows | What is missing | Working position and evidence needed |
|---|---|---|---|
| G1 | SOA.2 and SOA.3 (HV), SUP.2, SUP.3, UVL.1–UVL.7, §1 transient ceiling, §2 verification grid | published HV gate-oxide maximum covers 27 °C | Use 3.30 V as a working limit. High-line DC bias is 4.5 % below it. Qualify the terminal limits across temperature and bias with foundry reliability data or a documented derivation from applicable data. Then set the supply and temperature windows, UVLO bands, transient ceiling and grid from those limits. |
| G2 | SOA.5 | no operating `VDS` limit for conducting or other nonzero gate/body bias | Use the rail-class limit. The 3.3 V characterization bias (A.b2) needs supporting lifetime data for the relevant device biases. |
| G3 | EM.1–EM.2 | 105 °C current-density data and no published peak or pulsed rule | Use 0.5 on RMS and hold peak to the DC value. Black's equation gives 0.58 from 105 to 125 °C with assumed `n` = 2 and `Ea` = 0.7 eV. Qualify the factors with applicable hot DC and pulsed-current reliability data. |
| G4 | UVL.9–UVL.11, DRV.1–DRV.2, DT.1, ST.1–ST.2 | UVLO hold and response budget, rationale for the peak-current floors, and achievable output-stage overlap | Use the working values in the spec. Support the application budgets with circuit estimates and verify them with DC hold, rail-sequence and switching waveforms over the specified grids, including mismatch where specified. |
| G5 | SOA.6–SOA.8 | reverse operating limits for each junction over temperature, including isolation wells, and admissible forward injection current | Use the rail-class reverse and 0.30 V forward limits. Cite applicable ratings and check injection for the junction areas, biases and temperatures used. |

Keep these rows proposed until a later decision record cites the supporting
limits or circuit evidence and completes the applicable reviews. If the
qualified HV ceiling changes, re-derive the G1 operating limits and rebuild
the verification grid from them.

## 6. Draft rows: kept, changed, added

| Draft row | Result |
|---|---|
| `VDDL` 1.2 V ± 10 % | kept |
| `VDDH` 3.0–3.3 V | **revised** to 2.85–3.15 V (§2) |
| ≥ 150 / 200 mA peak at 27 °C | kept as proposed floors (G4); both edge-time rows bind independently |
| `t_pd` ≤ 20 ns, `t_r`/`t_f` ≤ 18 ns across PVT | kept |
| UVLO held low, ≥ 120 mV hysteresis | kept; bands, ramps, delays and hold test added |
| `I_Q` ≤ 60 µA / ≤ 10 µA at `IN` = 0, 27 °C | kept; **extended** to `IN` high, since a PWM driver rests in either state. Hot and cold values recorded only: the draft set no bound and there is no data to choose one |
| guard rings, DRC/LVS, EM | split into LT.1 and EM.1/EM.2. `klt` has no latch-up check known to this record, so LT.1 is a layout review |
| area ≤ 0.060 / 0.035 mm² | kept; the box's contents are defined. On-die decoupling counts against it |
| (none) | added DT.1, ST.1, ST.2, TIM.4, `f_sw` ≤ 1 MHz, inductance and decoupling conditions |

TIM.2 and TIM.3 require an average load-current magnitude of
`C_LOAD × 0.8 × VDDH / 18 ns` or more over the 10–90 % interval, in both
directions. At high line that is 2.52 nC / 18 ns = 140 mA in each direction,
a lower bound on the corresponding peak. The actual peaks depend on the
waveform. The symmetric edge targets give no basis for different source and
sink floors. G4 retains the draft peak floors until sizing and waveforms
support the chosen values.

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
