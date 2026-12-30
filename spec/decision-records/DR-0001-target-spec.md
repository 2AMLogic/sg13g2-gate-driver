# DR-0001: target specification

**Status: RATIFIED (partial)** — applies to the rows marked in the spec's
status table. The rows that depend on gaps G1–G5 (§5) remain proposed.
Ratification takes effect on merge after the EE and market reviewers both
approve the PR's current head.

This spec change for issue #1 follows the [ratification rules](../../CLAUDE.md).
See the [target specification](../target-spec.md).

Nothing here rests on simulation. Feasibility statements are hand estimates.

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
| 2.9 V ± 5 % | 2.76–3.04 V | 260 mV | unusual rail; less drive, less UVLO room |
| external 3.3 V with internal regulated gate rail | wider | set by regulator | regulator, its quiescent current and area, and a charge reservoir for 1 nF edges that does not fit 0.060 mm² |

The chosen window needs no internal rail. Its costs: **it cannot run from a
3.3 V rail**, and the user must hold ripple and transients inside ±5 % and keep
each power-path inductance ≤ 2 nH. The market review should judge whether that
is an acceptable product; if not, the regulated-rail option is a new record.

150 mV is a budget, not a proven margin. Illustration: 0.3 A changing in 3 ns
through 2 nH is 0.2 V. The design must therefore control output-stage slew or
decouple on die; the §5 ringing checks decide. The 2 nH figure is an assumed
short bond wire, not a characterized package.

With 1 nF, 2 nH and no external resistance, only the driver's own resistance
damps the output loop, and faster edges damp it less. The output-stage design
owns this: it may use slew control or on-die series resistance, and either
counts against the DRV and TIM rows.

## 3. UVLO windows

- `V_HR` max 2.70 V sits 150 mV under the 2.85 V low line. Band 2.40–2.70 V is
  about ±6 %, which calls for a bandgap-type reference (`sg13g2-bandgap` or a
  `Vbe`-based comparator). A MOS-threshold trip spreads far more over corners
  and temperature; the sibling `sky130-gate-driver` spec works this through.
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

## 5. Gaps for EE resolution

| Gap | Rows | What is missing | Proposed working position |
|---|---|---|---|
| G1 | SOA.2 and SOA.3 (HV), and the rows resting on them: SUP.2, SUP.3, UVL.1–UVL.7, §1 transient ceiling | HV gate-oxide limit is published only at 27 °C, while wear-out is normally worse hot | 3.30 V; `VDDH` max 3.15 V puts DC bias 4.5 % below it. This margin is a judgement, **not** a derivation |
| G2 | SOA.5 | no hot-carrier or conducting `VDS` limit, and no `VDS` limit off zero bias | rail-class limit; 3.3 V is the foundry's characterization bias (A.b2), not a lifetime rating |
| G3 | EM.1, EM.2 | current densities are for 105 °C; no peak or pulsed rule | 0.5 on RMS; peak held to the DC value. 0.5 comes from Black's equation assuming `n` = 2, `Ea` = 0.7 eV (105 → 125 °C gives 0.58); neither constant is from IHP |
| G4 | DT.1, UVL.9 | no derivation for the 0.5–5 ns dead-time window or the 5 mA hold current | keep both as working values until a design estimate or sibling measurement supports or replaces them |
| G5 | SOA.6–SOA.8 | no reverse operating limit for each junction, including the isolation wells, over temperature; no admissible forward injection current | keep the rail-class reverse and 0.30 V forward working values; resolving needs cited limits, and an injection-current check for the junction areas, biases and temperatures used |

These rows stay `proposed` until the EE review resolves them. −40 to 125 °C
(SUP.3) is the range G1 leaves open, and the supply window, UVLO bands and
transient ceiling follow from the 3.30 V working value, so they are held with
it. A hot limit below 3.30 V would change them.

## 6. Draft rows: kept, changed, added

| Draft row | Result |
|---|---|
| `VDDL` 1.2 V ± 10 % | kept |
| `VDDH` 3.0–3.3 V | **revised** to 2.85–3.15 V (§2) |
| ≥ 150 / 200 mA peak at 27 °C | kept as floors; corners and supply points now stated. The edge rows bind: a 2.52 V (80 % of 3.15 V) swing on 1 nF in 18 ns *averages* 140 mA, and the peak of a CMOS stage into a capacitor exceeds that average (at an estimated ratio of 1.3 to 1.5, about 180–210 mA). A stage that only just reaches 150 mA can miss TIM.2 |
| `t_pd` ≤ 20 ns, `t_r`/`t_f` ≤ 18 ns across PVT | kept |
| UVLO held low, ≥ 120 mV hysteresis | kept; bands, ramps, delays and hold test added |
| `I_Q` ≤ 60 µA / ≤ 10 µA at `IN` = 0, 27 °C | kept; **extended** to `IN` high, since a PWM driver rests in either state. Hot and cold values recorded only: the draft set no bound and there is no data to choose one |
| guard rings, DRC/LVS, EM | split into LT.1 and EM.1/EM.2. `klt` has no latch-up check known to this record, so LT.1 is a layout review |
| area ≤ 0.060 / 0.035 mm² | kept; the box's contents are defined. On-die decoupling counts against it |
| (none) | added DT.1, ST.1, ST.2, TIM.4, `f_sw` ≤ 1 MHz, inductance and decoupling conditions |

New numbers with no external source. They are design targets chosen by
judgement: ST.1 (0.15 nC, 5 % of the ~3 nC load charge), ST.2 (50 mA), UVL.10
(500 ns), UVL.11 and the release-completion deadline (10 µs), SUP.4, SUP.6,
SUP.7 and the ramp rates. DT.1 and UVL.9 are also new and are held under G4.

UVLO release is read where `OUT` leaves the 0.20 V low bound, so a finite
output edge is not counted as an undervoltage violation. The completion
deadline and the band on the release threshold still reject early pulses.

ST.1 and ST.2 use the full input half-period (500 ns) for both charge and
peak current. A 20 ns window can end at the TIM.1 deadline for the output
midpoint, before the edge finishes. The half-period includes the entire
TIM.4 settling interval and counts any later current before the next edge.

## 7. Consequences

- Testbenches (#2, #3) inherit §2–§6 of the spec.
- A result that misses a row is recorded as a miss. Rows change only by a later
  record.
