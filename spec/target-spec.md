# sg13g2-gate-driver — target specification

**Status: RATIFIED (partial)** — takes effect on merge after the EE and market
reviewers both approve the PR's current head. See the
[ratification rules](../CLAUDE.md).

| Rows | Status |
|---|---|
| SUP.1, SUP.4–SUP.7; the §1 port table and the paragraph on internal and 3.3 V rails; §2; §3 except UVL.1–UVL.7 and UVL.9; §4 except DT.1; SOA.1, SOA.4; the `sg13_lv` halves of SOA.2 and SOA.3 | **RATIFIED** |
| SUP.2, SUP.3, UVL.1–UVL.7, the §1 transient ceiling and the `sg13_hv` halves of SOA.2 and SOA.3 (all gap G1); SOA.5 (G2); EM.1 and EM.2 (G3); DT.1 and UVL.9 (G4); SOA.6–SOA.8 (G5) | **proposed**, pending EE resolution. Designs still check against the working values, and §2 builds its grid from them |

Every value is a design target or a future verification condition, not a
measured result. Nothing has been designed or simulated. Reasons, trade-offs and
open gaps are in
[DR-0001](decision-records/DR-0001-target-spec.md).

## 1. Function, ports and rated conditions

Single-channel, non-inverting low-side gate driver: a 1.2 V PWM input drives a
3.0 V class CMOS output into a capacitive gate load, with UVLO on both rails.

| Port | Meaning |
|---|---|
| `VDDH` | 3.0 V driver supply, referenced to `GND` |
| `VDDL` | 1.2 V logic supply |
| `GND` | single ground and substrate |
| `IN` | logic input; `VIL` ≤ 0.3 `VDDL`, `VIH` ≥ 0.7 `VDDL`. Absolute range 0 to 1.32 V **independent of `VDDL`**, including `VDDL` = 0 V (powered-off tolerant) |
| `OUT` | gate-drive output |

| ID | Rating | Min | Nom | Max |
|---|---|---|---|---|
| SUP.1 | `VDDL` (1.2 V ± 10 %) | 1.08 V | 1.20 V | 1.32 V |
| SUP.2 | `VDDH` (3.0 V ± 5 %), at the pin, **including** DC error, ripple and load transients | 2.85 V | 3.00 V | 3.15 V |
| SUP.3 | Junction temperature | −40 °C | 27 °C | 125 °C |
| SUP.4 | Switching frequency | 0 | — | 1 MHz |
| SUP.5 | Load `C_LOAD`, `OUT` to `GND` | — | 1.0 nF | 1.0 nF |
| SUP.6 | Series inductance in each of `OUT`, `VDDH`, `GND` | 0 | — | 2 nH |
| SUP.7 | Board decoupling on `VDDH` to `GND` | 100 nF, ESL ≤ 1 nH | — | — |

No internally regulated or clamped rail is required. A 3.3 V rail is **outside
the rating**. A design that adds an internal rail must first amend this spec
with its range and ceiling.

**Transient ceiling.** At the device terminals, every sample must satisfy §5,
including `|VGS|` ≤ 3.30 V on every `sg13_hv` device. That leaves 150 mV above
`VDDH` maximum for bounce and ringing. `OUT` must stay within
−0.15 V … `VDDH`(t) + 0.15 V and never above 3.30 V.

## 2. Verification conditions

**Grid P45:** process {`tt`, `ff`, `ss`, `fs`, `sf`} (the `mos_*` sections of
both the LV and HV libraries) × temperature {−40, 27, 125} °C × supply point
{LL: `VDDH` 2.85 V, `VDDL` 1.08 V; NOM: 3.00 V, 1.20 V; HH: 3.15 V, 1.32 V}.
**Cross points:** (2.85 V, 1.32 V) and (3.15 V, 1.08 V) at all five process
corners and three temperatures (30 points). **P75** = P45 + cross points.
Resistor and capacitor model corners, where the design uses such devices, are
run at their min and max with `tt` MOS over the three temperatures and supply
points.

**Mismatch Monte Carlo** (UVLO thresholds, dead-time, shoot-through): 200 runs
per P45 point, recorded seed, with a mismatch-off run that reproduces nominal.
Plan a batch sweep of 9 000 mismatch runs per test (45 points × 200 runs).
No sample may violate a bound. If the models provide no mismatch for a device
family in use, the record says so.

**Switching stimulus:** `IN` 0 ↔ `VDDL`, 1 ns edges, 1 MHz, 50 % duty,
`C_LOAD` = 1.0 nF with no series resistance, maximum time step 100 ps. Measure
on the third cycle or later. Run with inductance 0 and with 2 nH (SUP.6), with
the SUP.7 decoupling in the latter. `VDDH`(t) is the on-die rail.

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
| UVL.7 | Low-line release margin | `VDDH` = 2.85 V releases (≥ 150 mV above `V_HR` max); `VDDL` = 1.08 V releases (≥ 80 mV above `V_LR` max); `OUT` then follows `IN` | P75 and MC |
| UVL.8 | Output low under UVLO | `V(OUT)` ≤ 0.20 V at every sample while either rail is undervoltage, for any allowed `IN`; after a falling crossing, from the end of the UVL.10 window | ramps and sequences below |
| UVL.9 | Active hold strength | with `VDDH` ≥ 1.8 V and either rail undervoltage, 5 mA forced into `OUT` gives `V(OUT)` ≤ 0.20 V | P45, DC |
| UVL.10 | Assertion delay | ≤ 500 ns from the rail crossing the measured falling threshold to `V(OUT)` ≤ 0.20 V | P45 |
| UVL.11 | Release delay | `OUT` follows `IN` within 10 µs of both rails reaching their supply-point values | P45 |

**Definitions.** A rail is *undervoltage* from power-off until it first reaches
its measured rising threshold, and again from the time it falls through its
measured falling threshold until it next reaches the rising one. Threshold
measurement: the swept rail ramps 0 → supply-point value → 0 at 1 V/ms, the
other rail held at its supply-point value, `IN` tied to `VDDL`(t).
`V_HR`/`V_LR` is the swept rail at the **release event**: the first sample of
the rising ramp with `V(OUT)` > 0.20 V. `V_HF`/`V_LF` is the swept rail at the
**assertion event**: the first sample of the falling ramp with `V(OUT)` <
0.5 `VDDH`(t). Later output transitions do not move it. From 500 ns after the
assertion event, UVL.8 applies until a release event on a later rising ramp;
no release can occur on the rest of the falling ramp. Below `VDDH` = 1.8 V, UVL.8 applies
with `C_LOAD` as the only external load.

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

**Assertion delay stimulus:** after release, step one rail at 1 V/µs from its
supply-point value to 0.3 V below the measured falling threshold, `IN` high.

**Ramp and sequencing matrix** (P45; each rail 0 ↔ supply-point value at both
1 V/ms and 1 V/µs; second rail starts 100 µs after the first reaches its final
value, or first reaches zero):

| Phase | Orders | `IN` |
|---|---|---|
| Startup | `VDDH` first; `VDDL` first; together | low; tied to `VDDL`(t); toggling 0 ↔ `VDDL`(t) at 1 MHz (1 V/µs only) |
| Shutdown | `VDDH` falls first; `VDDL` falls first; together | as above |
| Rail absent | `VDDH` cycles with `VDDL` = 0 V; `VDDL` cycles with `VDDH` = 0 V | low; driven 0 ↔ 1.32 V at 1 MHz |

**Rail-absent conditions** are a rated powered-off test of `IN` (§1), so a
failure is a product failure. `IN` is an ideal voltage source with no series
resistance and 1 ns edges. The absent rail is held at 0 V by an ideal source,
not left floating. UVL.8 and every §5 check apply; `VIL`/`VIH` do not.

## 4. Drive, timing and static rows

| ID | Parameter | Bound | Stretch | Over |
|---|---|---|---|---|
| DRV.1 | Peak source current | ≥ 150 mA | ≥ 300 mA | 27 °C: five corners × LL/NOM/HH |
| DRV.2 | Peak sink current | ≥ 200 mA | ≥ 300 mA | as DRV.1 |
| TIM.1 | Propagation delay, rising and falling | ≤ 20 ns | ≤ 12 ns | P75 |
| TIM.2 | Rise time 10–90 % | ≤ 18 ns | ≤ 10 ns | P75 |
| TIM.3 | Fall time 90–10 % | ≤ 18 ns | ≤ 10 ns | P75 |
| TIM.4 | Output swing | settles to ≥ `VDDH` − 50 mV and ≤ 50 mV within each half period | — | P75 |
| DT.1 | Break-before-make dead-time, each edge | 0.5 … 5 ns | — | P75 and MC |
| ST.1 | Shoot-through charge per edge | ≤ 0.15 nC | ≤ 0.05 nC | P75 and MC |
| ST.2 | Shoot-through peak current | ≤ 50 mA | — | P75 and MC |
| IQ.1 | Static `VDDH` current, `IN` = 0 and `IN` = `VDDL` | ≤ 60 µA | ≤ 30 µA | 27 °C: five corners × LL/NOM/HH |
| IQ.2 | Static `VDDL` current, both `IN` states | ≤ 10 µA | — | as IQ.1 |
| LT.1 | Latch-up | a double guard ring (one `ptap`, one `ntap`, continuous) around each HV output device; DRC and LVS clean | — | layout review of the GDS |
| AREA.1 | Macro bounding-box area, guard rings, power metal and on-die decoupling included; pads and sealring excluded | ≤ 0.060 mm² | ≤ 0.035 mm² | DRC-clean, LVS-matched layout |

**How each is measured** (switching stimulus of §2):

- *Drive rows:* TIM.2 and TIM.3 are the binding drive requirements. DRV.1 and
  DRV.2 are floors, and meeting them alone does not meet the edge rows.
- *Peak current:* maximum magnitude of the current in a 0 V source in series
  with `C_LOAD`, positive for source, negative for sink, inductance 0.
  Ringing runs report it but do not grade it.
- *Propagation delay:* `IN` crossing 0.5 `VDDL` to `OUT` crossing 0.5 `VDDH`,
  first crossing after the input edge.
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

## 5. Device stress (SOA)

Source: IHP SG13G2 Process Specification rev. 1.2, PDK v0.3.0 (PDF SHA-256
`974d505886ee62932a50c52c22fbc290db4a70d8a7ce129c0ca8d7934aee160e`).

**Geometry required for the published HV gate limit:** every `sg13_hv` NMOS
(including isolated) has `L` ≥ 0.6 µm and every `sg13_hv` PMOS `L` ≥ 0.5 µm.
LV devices use `L` ≥ 0.13 µm.

Basis codes: **P** published operating limit; **D** derived here (DR-0001 §4);
**G** gap for EE resolution. Values apply to both polarities (`|V|`) and to
MOS capacitors built from these devices.

| ID | Pair | `sg13_lv` | `sg13_hv` | Basis |
|---|---|---|---|---|
| SOA.1 | `VGS` | ≤ 1.65 V (§§2.1–2.3, at 125 °C) | ≤ 3.30 V (§§2.4–2.6, at 27 °C, `L` as above) | P: LV; HV at 27 °C |
| SOA.2 | `VGS` of HV at −40 and 125 °C; LV below 125 °C | ≤ 1.65 V | ≤ 3.30 V working limit | LV: D. **HV: G** |
| SOA.3 | `VGD`, `VGB` | ≤ 1.65 V | ≤ 3.30 V working limit | D: same oxide as `VGS`. **HV: G** away from 27 °C |
| SOA.4 | `VDS`, device off at zero bias (abs(`VGS`) and abs(`VBS`) ≤ 10 mV) | ≤ 1.65 V | ≤ 3.30 V | D: minimum breakdown 2.0 V (LV NMOS), 2.2 V (LV PMOS), 5.3 V (HV NMOS and PMOS), 5.2 V (isolated HV NMOS); characterization only, at `VGS` = `VBS` = 0 (A.f1, A.f2) |
| SOA.5 | `VDS`, every other bias (conducting, hot carrier, or off with gate or body bias) | ≤ 1.65 V | ≤ 3.30 V working limit | **G:** no published limit |
| SOA.6 | `VSB`, `VDB` reverse | ≤ 1.65 V | ≤ 3.30 V | **G:** junction breakdown ±12 V typical only (A.f3) |
| SOA.7 | `VSB`, `VDB` forward | ≤ 0.30 V | ≤ 0.30 V | **G:** no injection-current limit |
| SOA.8 | Isolated-device n-well to p-well and to substrate | ≤ 3.30 V reverse, ≤ 0.30 V forward | same | **G:** no published limit |

**Checks.** Evaluate SOA.1–SOA.8 on every device at every time sample,
including samples during startup initial conditions, and name the device and
pair of each worst value. Level shifters and output buffers are listed
explicitly in the record. Run:

1. **Supply extremes, switching:** P75, inductance 0 and 2 nH.
2. **Ringing:** 2 nH in each of `OUT`, `VDDH`, `GND` individually and all
   together, and 1 nH all together, with `C_LOAD` = 1.0 nF and zero added
   resistance, at P75. `OUT` also obeys the §1 excursion bounds.
3. **Sequencing:** the whole §3 matrix and both threshold ramps, at P45.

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
1 MHz, 50 % duty, 1.0 nF, 100 % of the time. `I_RMS` is taken over one full
period and `I_peak` over the same period, from the P75 switching runs
(inductance 0 and 2 nH), worst point. Each shared conductor carries the sum of
its branches. Current is assigned to drawn widths and cut counts from the
layout with the split between parallel paths stated; no uniform sharing is
assumed without extraction or a geometric argument. RMS bounds the average, so
unidirectional current is covered.
