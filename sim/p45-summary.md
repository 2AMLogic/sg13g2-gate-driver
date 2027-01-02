# P45 grading summary (part of issue #3)

[Every point, value, unit, limit and verdict](p45-points.csv). The grid pairs VDDH/VDDL at 2.85/1.08, 3.00/1.20 and 3.15/1.32 V. Each MOS corner applies to both libraries. The generic harness also expects 2.70 and 3.30 V, outside proposed SUP.2.

All functional limits below are **proposed**, including the §1 transient ceiling. IQ and DRV are graded only at 27 °C. Inductive DRV and ST results are diagnostic. Missing or invalid required data fail and stay in the denominator. Worst values are the measured values closest to or furthest beyond a bound.

Both switching swings use the §2 maximum step of 100 ps at 0 nH and 2 nH. [Switching and backfeed convergence](current-convergence.md) compares both methods at selected limits and extrema, including two marginal terminal peaks. Signed current ranges are diagnostic. The grade uses positive off-leg current for ST and magnitude for IN.2.

Only SOA.1 at its published polarity, geometry and temperature is ratified. Other terminal limits are proposed. Model flags use the PSP103 warning thresholds independently of stress grades. The JSON files retain simulator diagnostics.

## `iq` — Static VDDH and VDDL current with OUT open, both input states.

[Record](iq/records/20270102-043714-213ae96.md) · [Measurements](iq/corners/20270102-043714-213ae96/points.json)

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `iq_h_in0` | IQ.1 | ≤ 60 µA | 20.736 µA (`ff_27c_3.15v`) | 15 / 15 | 0 |
| `iq_h_in1` | IQ.1 | ≤ 60 µA | 20.733 µA (`ff_27c_3.15v`) | 15 / 15 | 0 |
| `iq_l_in0` | IQ.2 | ≤ 10 µA | 3.0263 nA (`ff_27c_3.15v`) | 15 / 15 | 0 |
| `iq_l_in1` | IQ.2 | ≤ 10 µA | 43.216 nA (`ff_27c_3.15v`) | 15 / 15 | 0 |

## `seq_vddh_absent_toggle` — VDDH absent while the other rail cycles at 1 V/us; IN = 0 <-> 1.32 V at 1 MHz, 1 ns edges.

[Record](seq_vddh_absent_toggle/records/20270102-072811-788d5c4.md) · [Measurements](seq_vddh_absent_toggle/corners/20270102-072811-788d5c4/points.json)

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `out_max` | UVL.8 | ≤ 0.2 V | 1.7472e-09 V (`ss_-40c_2.85v`) | 45 / 45 | 0 |
| `i_in_pk` | IN.2 | ≤ 1 mA | 42.383 µA (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `i_h_pk` | IN.2 | ≤ 1 mA | 31.232 µA (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `i_in_dc_on` | IN.2 | ≤ 5 µA | 0.50216 nA (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `i_in_dc_off` | IN.2 | ≤ 5 µA | 1.129 nA (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `i_h_dc_on` | IN.2 | ≤ 5 µA | 0.33349 nA (`ff_125c_3.15v`) | 45 / 45 | 0 |

## `seq_vddl_absent_hi` — VDDL absent while the other rail cycles at 1 V/us; IN = 1.32 V held.

[Record](seq_vddl_absent_hi/records/20270102-072812-788d5c4.md) · [Measurements](seq_vddl_absent_hi/corners/20270102-072812-788d5c4/points.json)

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `out_max` | UVL.8 | ≤ 0.2 V | 0.0018415 V (`ss_-40c_2.85v`) | 45 / 45 | 0 |
| `i_in_pk` | IN.2 | ≤ 5 µA | 0.017338 nA (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `i_l_pk` | IN.2 | ≤ 5 µA | 27.601 nA (`ff_-40c_2.85v`) | 45 / 45 | 0 |
| `i_in_dc_on` | IN.2 | ≤ 5 µA | 0.016867 nA (`ff_125c_2.85v`) | 45 / 45 | 0 |
| `i_in_dc_off` | IN.2 | ≤ 5 µA | 0.016867 nA (`ff_125c_2.85v`) | 45 / 45 | 0 |
| `i_l_dc_on` | IN.2 | ≤ 5 µA | 0.21902 nA (`ss_27c_3.15v`) | 45 / 45 | 0 |

## `seq_vddl_absent_toggle` — VDDL absent while the other rail cycles at 1 V/us; IN = 0 <-> 1.32 V at 1 MHz, 1 ns edges.

[Record](seq_vddl_absent_toggle/records/20270102-072814-788d5c4.md) · [Measurements](seq_vddl_absent_toggle/corners/20270102-072814-788d5c4/points.json)

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `out_max` | UVL.8 | ≤ 0.2 V | 0.0018414 V (`ss_-40c_2.85v`) | 45 / 45 | 0 |
| `i_in_pk` | IN.2 | ≤ 1 mA | 1.4387 µA (`ss_125c_3.00v`) | 45 / 45 | 0 |
| `i_l_pk` | IN.2 | ≤ 1 mA | 873.73 nA (`ff_-40c_2.85v`) | 45 / 45 | 0 |
| `i_in_dc_on` | IN.2 | ≤ 5 µA | 1.1126 nA (`ff_125c_2.85v`) | 45 / 45 | 0 |
| `i_in_dc_off` | IN.2 | ≤ 5 µA | 1.1126 nA (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `i_l_dc_on` | IN.2 | ≤ 5 µA | 0.38036 nA (`ff_125c_2.85v`) | 45 / 45 | 0 |

## `sw_full_l0` — Switching, IN 0 <-> vddl_val, 0 in OUT/VDDH/GND paths, 1.0 nF.

[Record](sw_full_l0/records/20270102-075847-d63667c.md) · [Measurements](sw_full_l0/corners/20270102-075847-d63667c/points.json)

[Terminal stress](sw_full_l0/corners/20270102-075847-d63667c/stress.csv) passes at 45/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Largest peak 3.264 V VBD on `xlsp2` at `ff_125c_3.15v`. 7690 peaks above model thresholds.

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `t_pd_r` | TIM.1 | > 0 ns, ≤ 20 ns | 19.684 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `t_pd_f` | TIM.1 | > 0 ns, ≤ 20 ns | 16.833 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `t_rise` | TIM.2 | > 0 ns, ≤ 18 ns | 13.892 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `t_fall` | TIM.3 | > 0 ns, ≤ 18 ns | 9.82 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `v_hi_gap` | TIM.4 | ≥ -0.05 V | -7.6115e-08 V (`ff_125c_2.85v`) | 45 / 45 | 0 |
| `v_lo` | TIM.4 | ≤ 0.05 V | 4.0837e-07 V (`ff_125c_2.85v`) | 45 / 45 | 0 |
| `dt_r` | DT.1 | ≥ 0.5 ns, ≤ 5 ns | 0.68087 ns (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `dt_f` | DT.1 | ≥ 0.5 ns, ≤ 5 ns | 0.50886 ns (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `q_st_r` | ST.1 | ≤ 150 pC | 0.068979 pC (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `q_st_f` | ST.1 | ≤ 150 pC | 0.20316 pC (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `i_st_r` | ST.2 | ≤ 50 mA | 659.59 µA (`ss_-40c_3.15v`) | 45 / 45 | 0 |
| `i_st_f` | ST.2 | ≤ 50 mA | 994.46 µA (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `out_min` | §1 excursion (G1) | ≥ -0.15 V | -0.0053593 V (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `out_max_gap` | §1 excursion (G1) | ≤ 0.15 V | 0.007694 V (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `out_max` | §1 excursion (G1) | ≤ 3.3 V | 3.1577 V (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `i_src` | DRV.1 | ≥ 150 mA | 259.19 mA (`ss_27c_2.85v`) | 15 / 15 | 0 |
| `i_sink` | DRV.2 | ≥ 200 mA | 370.98 mA (`ss_27c_2.85v`) | 15 / 15 | 0 |

## `sw_full_l2` — Switching, IN 0 <-> vddl_val, 2n in OUT/VDDH/GND paths, 1.0 nF.

[Record](sw_full_l2/records/20270102-075636-d63667c.md) · [Measurements](sw_full_l2/corners/20270102-075636-d63667c/points.json)

[Terminal stress](sw_full_l2/corners/20270102-075636-d63667c/stress.csv) passes at 0/45 points. 0 unevaluable. **5 points with observed SOA.1 violations**. Largest peak 3.531 V VBD on `xopm` at `ff_-40c_3.15v`. 9103 peaks above model thresholds.

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `t_pd_r` | TIM.1 | > 0 ns, ≤ 20 ns | 20.071 ns (`ss_125c_2.85v`) | 44 / 45 | 0 |
| `t_pd_f` | TIM.1 | > 0 ns, ≤ 20 ns | 17.287 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `t_rise` | TIM.2 | > 0 ns, ≤ 18 ns | 15.893 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `t_fall` | TIM.3 | > 0 ns, ≤ 18 ns | 11.818 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `v_hi_gap` | TIM.4 | ≥ -0.05 V | -7.6115e-08 V (`ff_125c_2.85v`) | 45 / 45 | 0 |
| `v_lo` | TIM.4 | ≤ 0.05 V | 4.0837e-07 V (`ff_125c_2.85v`) | 45 / 45 | 0 |
| `dt_r` | DT.1 | ≥ 0.5 ns, ≤ 5 ns | 0.73506 ns (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `dt_f` | DT.1 | ≥ 0.5 ns, ≤ 5 ns | 0.53782 ns (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `out_min` | §1 excursion (G1) | ≥ -0.15 V | -0.50242 V (`ff_-40c_3.15v`) | 1 / 45 | 0 |
| `out_max_gap` | §1 excursion (G1) | ≤ 0.15 V | 0.40195 V (`sf_-40c_3.15v`) | 0 / 45 | 0 |
| `out_max` | §1 excursion (G1) | ≤ 3.3 V | 3.4915 V (`ff_-40c_3.15v`) | 35 / 45 | 0 |

## `sw_lim_l0` — Switching, IN 0.3*vddl_val <-> 0.7*vddl_val, 0 in OUT/VDDH/GND paths, 1.0 nF.

[Record](sw_lim_l0/records/20270102-080409-aa29cce.md) · [Measurements](sw_lim_l0/corners/20270102-080409-aa29cce/points.json)

[Terminal stress](sw_lim_l0/corners/20270102-080409-aa29cce/stress.csv) passes at 45/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Largest peak 3.264 V VBD on `xlsp2` at `ff_125c_3.15v`. 7677 peaks above model thresholds.

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `t_pd_r` | TIM.1 | > 0 ns, ≤ 20 ns | 20.487 ns (`ss_-40c_2.85v`) | 44 / 45 | 0 |
| `t_pd_f` | TIM.1 | > 0 ns, ≤ 20 ns | 17.598 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `t_rise` | TIM.2 | > 0 ns, ≤ 18 ns | 13.893 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `t_fall` | TIM.3 | > 0 ns, ≤ 18 ns | 9.82 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `v_hi_gap` | TIM.4 | ≥ -0.05 V | -7.6115e-08 V (`ff_125c_2.85v`) | 45 / 45 | 0 |
| `v_lo` | TIM.4 | ≤ 0.05 V | 4.0837e-07 V (`ff_125c_2.85v`) | 45 / 45 | 0 |
| `dt_r` | DT.1 | ≥ 0.5 ns, ≤ 5 ns | 0.68088 ns (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `dt_f` | DT.1 | ≥ 0.5 ns, ≤ 5 ns | 0.50886 ns (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `q_st_r` | ST.1 | ≤ 150 pC | 0.068972 pC (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `q_st_f` | ST.1 | ≤ 150 pC | 0.20312 pC (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `i_st_r` | ST.2 | ≤ 50 mA | 660.17 µA (`ss_-40c_3.15v`) | 45 / 45 | 0 |
| `i_st_f` | ST.2 | ≤ 50 mA | 994.45 µA (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `out_min` | §1 excursion (G1) | ≥ -0.15 V | -0.0053588 V (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `out_max_gap` | §1 excursion (G1) | ≤ 0.15 V | 0.0076943 V (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `out_max` | §1 excursion (G1) | ≤ 3.3 V | 3.1577 V (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `i_src` | DRV.1 | ≥ 150 mA | 259.19 mA (`ss_27c_2.85v`) | 15 / 15 | 0 |
| `i_sink` | DRV.2 | ≥ 200 mA | 370.99 mA (`ss_27c_2.85v`) | 15 / 15 | 0 |

## `sw_lim_l2` — Switching, IN 0.3*vddl_val <-> 0.7*vddl_val, 2n in OUT/VDDH/GND paths, 1.0 nF.

[Record](sw_lim_l2/records/20270102-080213-aa29cce.md) · [Measurements](sw_lim_l2/corners/20270102-080213-aa29cce/points.json)

[Terminal stress](sw_lim_l2/corners/20270102-080213-aa29cce/stress.csv) passes at 0/45 points. 0 unevaluable. **5 points with observed SOA.1 violations**. Largest peak 3.637 V VBD on `xlsp2` at `ff_-40c_3.15v`. 9096 peaks above model thresholds.

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `t_pd_r` | TIM.1 | > 0 ns, ≤ 20 ns | 21 ns (`ss_-40c_2.85v`) | 43 / 45 | 0 |
| `t_pd_f` | TIM.1 | > 0 ns, ≤ 20 ns | 18.052 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `t_rise` | TIM.2 | > 0 ns, ≤ 18 ns | 15.893 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `t_fall` | TIM.3 | > 0 ns, ≤ 18 ns | 11.818 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `v_hi_gap` | TIM.4 | ≥ -0.05 V | -7.6115e-08 V (`ff_125c_2.85v`) | 45 / 45 | 0 |
| `v_lo` | TIM.4 | ≤ 0.05 V | 4.0837e-07 V (`ff_125c_2.85v`) | 45 / 45 | 0 |
| `dt_r` | DT.1 | ≥ 0.5 ns, ≤ 5 ns | 0.7351 ns (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `dt_f` | DT.1 | ≥ 0.5 ns, ≤ 5 ns | 0.53791 ns (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `out_min` | §1 excursion (G1) | ≥ -0.15 V | -0.50233 V (`ff_-40c_3.15v`) | 1 / 45 | 0 |
| `out_max_gap` | §1 excursion (G1) | ≤ 0.15 V | 0.40178 V (`sf_-40c_3.15v`) | 0 / 45 | 0 |
| `out_max` | §1 excursion (G1) | ≤ 3.3 V | 3.4903 V (`ff_-40c_3.15v`) | 35 / 45 | 0 |

## `uvh_hi` — VDDH UVLO threshold ramp at 1 V/ms, IN = VDDL (sustained high), 1.0 nF load.

[Record](uvh_hi/records/20270102-063815-d0fe8b1.md) · [Measurements](uvh_hi/corners/20270102-063815-d0fe8b1/points.json)

[Terminal stress](uvh_hi/corners/20270102-063815-d0fe8b1/stress.csv) passes at 42/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Largest peak -3.195 V VDS on `xbbp4` at `sf_-40c_3.15v`. 3715 peaks above model thresholds.

OUT release (`v_hr`) falls in the proposed band at 18/45 points. Detector trip (`v_det_r`, diagnostic) spans 1.988–2.7211 V and falls in that band at 18/45. An in-band release masks a low detector trip at 0 points. The widest interval across an event is 164.9 ps. [Solver comparison](ramp-convergence.md).

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `v_hr` | UVL.1 | ≥ 2.4 V, ≤ 2.7 V | 1.988 V (`ff_125c_2.85v`) | 18 / 45 | 0 |
| `v_hf` | UVL.2 | ≥ 2.2 V, ≤ 2.55 V | 1.8999 V (`ff_125c_2.85v`) | 27 / 45 | 0 |
| `hyst` | UVL.3 | ≥ 0.12 V, ≤ 0.35 V | 0.088035 V (`ff_125c_3.00v`) | 21 / 45 | 0 |
| `t_compl` | UVL.1 | ≤ 10000 ns | 7.6012 ns (`fs_125c_3.15v`) | 45 / 45 | 0 |
| `compl_min` | UVL.1 | ≥ 0 V | 7.8975e-05 V (`fs_-40c_2.85v`) | 45 / 45 | 0 |
| `vout_pre` | UVL.8 | ≤ 0.2 V | 0.19995 V (`tt_27c_2.85v`) | 45 / 45 | 0 |
| `vout_post` | UVL.8 | ≤ 0.2 V | 0.016832 V (`ff_125c_3.00v`) | 45 / 45 | 0 |

## `uvh_lo` — VDDH UVLO threshold ramp at 1 V/ms, IN = 0.7 VDDL (logic-limit high), 1.0 nF load.

[Record](uvh_lo/records/20270102-063833-d0fe8b1.md) · [Measurements](uvh_lo/corners/20270102-063833-d0fe8b1/points.json)

[Terminal stress](uvh_lo/corners/20270102-063833-d0fe8b1/stress.csv) passes at 42/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Largest peak -3.195 V VDS on `xbbp4` at `sf_-40c_3.15v`. 3722 peaks above model thresholds.

OUT release (`v_hr`) falls in the proposed band at 18/45 points. Detector trip (`v_det_r`, diagnostic) spans 1.988–2.7211 V and falls in that band at 18/45. An in-band release masks a low detector trip at 0 points. The widest interval across an event is 117.3 ps. [Solver comparison](ramp-convergence.md).

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `v_hr` | UVL.1 | ≥ 2.4 V, ≤ 2.7 V | 1.988 V (`ff_125c_2.85v`) | 18 / 45 | 0 |
| `v_hf` | UVL.2 | ≥ 2.2 V, ≤ 2.55 V | 1.8999 V (`ff_125c_3.15v`) | 27 / 45 | 0 |
| `hyst` | UVL.3 | ≥ 0.12 V, ≤ 0.35 V | 0.088035 V (`ff_125c_3.00v`) | 21 / 45 | 0 |
| `t_compl` | UVL.1 | ≤ 10000 ns | 7.564 ns (`fs_125c_3.00v`) | 45 / 45 | 0 |
| `compl_min` | UVL.1 | ≥ 0 V | 0.00046302 V (`ss_27c_3.00v`) | 45 / 45 | 0 |
| `vout_pre` | UVL.8 | ≤ 0.2 V | 0.19996 V (`ff_27c_3.15v`) | 45 / 45 | 0 |
| `vout_post` | UVL.8 | ≤ 0.2 V | 0.016832 V (`ff_125c_3.00v`) | 45 / 45 | 0 |

## `uvl_07` — VDDL UVLO threshold ramp at 1 V/ms, IN = 0.7 VDDL(t), 1.0 nF load. Level shifter starts low.

[Record](uvl_07/records/20270102-063826-d0fe8b1.md) · [Measurements](uvl_07/corners/20270102-063826-d0fe8b1/points.json)

[Terminal stress](uvl_07/corners/20270102-063826-d0fe8b1/stress.csv) passes at 31/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Largest peak 3.47 V VGB on `xundn` at `ss_-40c_3.15v`. 8552 peaks above model thresholds.

OUT release (`v_hr`) falls in the proposed band at 37/45 points. Detector trip (`v_det_r`, diagnostic) spans 0.51999–0.95354 V and falls in that band at 24/45. An in-band release masks a low detector trip at 16 points. The widest interval across an event is 113.8 ps. [Solver comparison](ramp-convergence.md).

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `v_hr` | UVL.4 | ≥ 0.85 V, ≤ 1 V | 0.80998 V (`ff_125c_2.85v`) | 37 / 45 | 0 |
| `v_hf` | UVL.5 | ≥ 0.7 V, ≤ 0.88 V | 0.51964 V (`ff_125c_2.85v`) | 33 / 45 | 0 |
| `hyst` | UVL.6 | ≥ 0.12 V, ≤ 0.25 V | 0.30441 V (`ff_125c_3.15v`) | 42 / 45 | 0 |
| `t_compl` | UVL.4 | ≤ 10000 ns | 5.7838 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `compl_min` | UVL.4 | ≥ 0 V | 0.00016716 V (`ss_-40c_2.85v`) | 45 / 45 | 0 |
| `vout_pre` | UVL.8 | ≤ 0.2 V | 0.19998 V (`fs_27c_3.15v`) | 45 / 45 | 0 |
| `vout_post` | UVL.8 | ≤ 0.2 V | 3.7159e-07 V (`ff_125c_2.85v`) | 45 / 45 | 0 |

## `uvl_07_on` — VDDL UVLO threshold ramp at 1 V/ms, IN = 0.7 VDDL(t), 1.0 nF load. Level shifter starts high.

[Record](uvl_07_on/records/20270102-063838-d0fe8b1.md) · [Measurements](uvl_07_on/corners/20270102-063838-d0fe8b1/points.json)

[Terminal stress](uvl_07_on/corners/20270102-063838-d0fe8b1/stress.csv) passes at 31/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Largest peak 3.47 V VGB on `xundn` at `ss_-40c_3.15v`. 6260 peaks above model thresholds.

OUT release (`v_hr`) falls in the proposed band at 24/45 points. Detector trip (`v_det_r`, diagnostic) spans 0.51999–0.95354 V and falls in that band at 24/45. An in-band release masks a low detector trip at 0 points. The widest interval across an event is 123 ps. [Solver comparison](ramp-convergence.md).

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `v_hr` | UVL.4 | ≥ 0.85 V, ≤ 1 V | 0.51999 V (`ff_125c_2.85v`) | 24 / 45 | 0 |
| `v_hf` | UVL.5 | ≥ 0.7 V, ≤ 0.88 V | 0.51964 V (`ff_125c_2.85v`) | 33 / 45 | 0 |
| `hyst` | UVL.6 | ≥ 0.12 V, ≤ 0.25 V | 0.00029419 V (`ff_125c_3.15v`) | 1 / 45 | 0 |
| `t_compl` | UVL.4 | ≤ 10000 ns | 5.8029 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `compl_min` | UVL.4 | ≥ 0 V | 0.00025576 V (`tt_-40c_3.00v`) | 45 / 45 | 0 |
| `vout_pre` | UVL.8 | ≤ 0.2 V | 0.19987 V (`fs_125c_3.15v`) | 45 / 45 | 0 |
| `vout_post` | UVL.8 | ≤ 0.2 V | 3.7159e-07 V (`ff_125c_2.85v`) | 45 / 45 | 0 |

## `uvl_track` — VDDL UVLO threshold ramp at 1 V/ms, IN = VDDL(t), 1.0 nF load. Level shifter starts low.

[Record](uvl_track/records/20270102-063805-d0fe8b1.md) · [Measurements](uvl_track/corners/20270102-063805-d0fe8b1/points.json)

[Terminal stress](uvl_track/corners/20270102-063805-d0fe8b1/stress.csv) passes at 31/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Largest peak 3.47 V VGB on `xundn` at `ss_-40c_3.15v`. 8551 peaks above model thresholds.

OUT release (`v_hr`) falls in the proposed band at 37/45 points. Detector trip (`v_det_r`, diagnostic) spans 0.51999–0.95354 V and falls in that band at 24/45. An in-band release masks a low detector trip at 16 points. The widest interval across an event is 101.7 ps. [Solver comparison](ramp-convergence.md).

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `v_hr` | UVL.4 | ≥ 0.85 V, ≤ 1 V | 0.80998 V (`ff_125c_2.85v`) | 37 / 45 | 0 |
| `v_hf` | UVL.5 | ≥ 0.7 V, ≤ 0.88 V | 0.51964 V (`ff_125c_2.85v`) | 33 / 45 | 0 |
| `hyst` | UVL.6 | ≥ 0.12 V, ≤ 0.25 V | 0.30441 V (`ff_125c_3.15v`) | 42 / 45 | 0 |
| `t_compl` | UVL.4 | ≤ 10000 ns | 5.7947 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `compl_min` | UVL.4 | ≥ 0 V | 0.00044723 V (`ss_27c_3.00v`) | 45 / 45 | 0 |
| `vout_pre` | UVL.8 | ≤ 0.2 V | 0.19996 V (`tt_125c_3.00v`) | 45 / 45 | 0 |
| `vout_post` | UVL.8 | ≤ 0.2 V | 3.7156e-07 V (`ff_125c_2.85v`) | 45 / 45 | 0 |

## `uvl_track_on` — VDDL UVLO threshold ramp at 1 V/ms, IN = VDDL(t), 1.0 nF load. Level shifter starts high.

[Record](uvl_track_on/records/20270102-063821-d0fe8b1.md) · [Measurements](uvl_track_on/corners/20270102-063821-d0fe8b1/points.json)

[Terminal stress](uvl_track_on/corners/20270102-063821-d0fe8b1/stress.csv) passes at 31/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Largest peak 3.47 V VGB on `xundn` at `ss_-40c_3.15v`. 6262 peaks above model thresholds.

OUT release (`v_hr`) falls in the proposed band at 24/45 points. Detector trip (`v_det_r`, diagnostic) spans 0.51999–0.95354 V and falls in that band at 24/45. An in-band release masks a low detector trip at 0 points. The widest interval across an event is 118.1 ps. [Solver comparison](ramp-convergence.md).

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `v_hr` | UVL.4 | ≥ 0.85 V, ≤ 1 V | 0.51999 V (`ff_125c_2.85v`) | 24 / 45 | 0 |
| `v_hf` | UVL.5 | ≥ 0.7 V, ≤ 0.88 V | 0.51964 V (`ff_125c_2.85v`) | 33 / 45 | 0 |
| `hyst` | UVL.6 | ≥ 0.12 V, ≤ 0.25 V | 0.00029422 V (`ff_125c_3.15v`) | 1 / 45 | 0 |
| `t_compl` | UVL.4 | ≤ 10000 ns | 5.8244 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `compl_min` | UVL.4 | ≥ 0 V | 0.00030224 V (`fs_125c_2.85v`) | 45 / 45 | 0 |
| `vout_pre` | UVL.8 | ≤ 0.2 V | 0.19993 V (`ss_-40c_3.15v`) | 45 / 45 | 0 |
| `vout_post` | UVL.8 | ≤ 0.2 V | 3.7154e-07 V (`ff_125c_2.85v`) | 45 / 45 | 0 |
