# P45 grading summary (part of issue #3)

[Every point, value, unit, limit and verdict](p45-points.csv). The grid pairs VDDH/VDDL at 2.85/1.08, 3.00/1.20 and 3.15/1.32 V. Each MOS corner applies to both libraries. The generic harness also expects 2.70 and 3.30 V, outside proposed SUP.2.

All functional limits below are **proposed**, including the §1 transient ceiling. IQ and DRV are graded only at 27 °C. Inductive DRV and ST results are diagnostic. Missing or invalid required data fail and stay in the denominator. Worst values are the measured values closest to or furthest beyond a bound.

Only SOA.1 at its published polarity, geometry and temperature is ratified. Other terminal limits are proposed. Model flags use the PSP103 warning thresholds independently of stress grades. The JSON files retain simulator diagnostics.

## `iq` — Static VDDH and VDDL current with OUT open, both input states.

[Record](iq/records/20270102-043714-213ae96.md) · [Measurements](iq/corners/20270102-043714-213ae96/points.json)

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `iq_h_in0` | IQ.1 | ≤ 60 µA | 20.736 µA (`ff_27c_3.15v`) | 15 / 15 | 0 |
| `iq_h_in1` | IQ.1 | ≤ 60 µA | 20.733 µA (`ff_27c_3.15v`) | 15 / 15 | 0 |
| `iq_l_in0` | IQ.2 | ≤ 10 µA | 0.0030263 µA (`ff_27c_3.15v`) | 15 / 15 | 0 |
| `iq_l_in1` | IQ.2 | ≤ 10 µA | 0.043216 µA (`ff_27c_3.15v`) | 15 / 15 | 0 |

## `seq_vddh_absent_toggle` — VDDH absent while the other rail cycles at 1 V/us; IN = 0 <-> 1.32 V at 1 MHz, 1 ns edges.

[Record](seq_vddh_absent_toggle/records/20270102-064108-18e3d61.md) · [Measurements](seq_vddh_absent_toggle/corners/20270102-064108-18e3d61/points.json)

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `out_max` | UVL.8 | ≤ 0.2 V | 1.7465e-09 V (`ss_-40c_2.85v`) | 45 / 45 | 0 |
| `i_in_pk` | IN.2 | ≤ 1 mA | 42.371 µA (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `i_h_pk` | IN.2 | ≤ 1 mA | 27.458 µA (`sf_-40c_3.15v`) | 45 / 45 | 0 |
| `i_in_dc_on` | IN.2 | ≤ 5 µA | 0.25046 µA (`sf_-40c_3.15v`) | 45 / 45 | 0 |
| `i_in_dc_off` | IN.2 | ≤ 5 µA | 0.0079291 µA (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `i_h_dc_on` | IN.2 | ≤ 5 µA | 1.6502 µA (`fs_27c_2.85v`) | 45 / 45 | 0 |

## `seq_vddl_absent_hi` — VDDL absent while the other rail cycles at 1 V/us; IN = 1.32 V held.

[Record](seq_vddl_absent_hi/records/20270102-064110-18e3d61.md) · [Measurements](seq_vddl_absent_hi/corners/20270102-064110-18e3d61/points.json)

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `out_max` | UVL.8 | ≤ 0.2 V | 0.0016818 V (`ss_-40c_2.85v`) | 45 / 45 | 0 |
| `i_in_pk` | IN.2 | ≤ 5 µA | 1.7486e-05 µA (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `i_l_pk` | IN.2 | ≤ 5 µA | 0.046921 µA (`sf_-40c_2.85v`) | 45 / 45 | 0 |
| `i_in_dc_on` | IN.2 | ≤ 5 µA | 1.6867e-05 µA (`ff_125c_2.85v`) | 45 / 45 | 0 |
| `i_in_dc_off` | IN.2 | ≤ 5 µA | 1.6867e-05 µA (`ff_125c_2.85v`) | 45 / 45 | 0 |
| `i_l_dc_on` | IN.2 | ≤ 5 µA | 0.00021889 µA (`ss_27c_3.15v`) | 45 / 45 | 0 |

## `seq_vddl_absent_toggle` — VDDL absent while the other rail cycles at 1 V/us; IN = 0 <-> 1.32 V at 1 MHz, 1 ns edges.

[Record](seq_vddl_absent_toggle/records/20270102-064111-18e3d61.md) · [Measurements](seq_vddl_absent_toggle/corners/20270102-064111-18e3d61/points.json)

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `out_max` | UVL.8 | ≤ 0.2 V | 0.0016492 V (`ss_27c_2.85v`) | 45 / 45 | 0 |
| `i_in_pk` | IN.2 | ≤ 1 mA | 1.4154 µA (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `i_l_pk` | IN.2 | ≤ 1 mA | 0.8362 µA (`ff_-40c_2.85v`) | 45 / 45 | 0 |
| `i_in_dc_on` | IN.2 | ≤ 5 µA | 0.0079374 µA (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `i_in_dc_off` | IN.2 | ≤ 5 µA | 0.0079299 µA (`ff_-40c_2.85v`) | 45 / 45 | 0 |
| `i_l_dc_on` | IN.2 | ≤ 5 µA | 0.01433 µA (`ff_-40c_2.85v`) | 45 / 45 | 0 |

## `sw_full_l0` — Switching, IN 0 <-> vddl_val, 0 in OUT/VDDH/GND paths, 1.0 nF.

[Record](sw_full_l0/records/20270102-043141-213ae96.md) · [Measurements](sw_full_l0/corners/20270102-043141-213ae96/points.json)

[Terminal stress](sw_full_l0/corners/20270102-043141-213ae96/stress.csv) passes at 45/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Largest peak 3.264 V VBD on `xlsp2` at `ff_125c_3.15v`. 7665 peaks above model thresholds.

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `t_pd_r` | TIM.1 | > 0 ns, ≤ 20 ns | 19.689 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `t_pd_f` | TIM.1 | > 0 ns, ≤ 20 ns | 16.84 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `t_rise` | TIM.2 | > 0 ns, ≤ 18 ns | 13.893 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `t_fall` | TIM.3 | > 0 ns, ≤ 18 ns | 9.8197 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `v_hi_gap` | TIM.4 | ≥ -0.05 V | -7.6115e-08 V (`ff_125c_2.85v`) | 45 / 45 | 0 |
| `v_lo` | TIM.4 | ≤ 0.05 V | 4.0837e-07 V (`ff_125c_2.85v`) | 45 / 45 | 0 |
| `dt_r` | DT.1 | ≥ 0.5 ns, ≤ 5 ns | 0.66239 ns (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `dt_f` | DT.1 | ≥ 0.5 ns, ≤ 5 ns | 0.49547 ns (`ff_-40c_3.15v`) | 44 / 45 | 0 |
| `q_st_r` | ST.1 | ≤ 150 pC | 8.6408 pC (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `q_st_f` | ST.1 | ≤ 150 pC | 9.4507 pC (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `i_st_r` | ST.2 | ≤ 50 mA | 2.7834 mA (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `i_st_f` | ST.2 | ≤ 50 mA | 3.7939 mA (`tt_-40c_3.15v`) | 45 / 45 | 0 |
| `out_min` | §1 excursion (G1) | ≥ -0.15 V | -0.0052804 V (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `out_max_gap` | §1 excursion (G1) | ≤ 0.15 V | 0.0075602 V (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `out_max` | §1 excursion (G1) | ≤ 3.3 V | 3.1576 V (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `i_src` | DRV.1 | ≥ 150 mA | 259.49 mA (`ss_27c_2.85v`) | 15 / 15 | 0 |
| `i_sink` | DRV.2 | ≥ 200 mA | 371.1 mA (`ss_27c_2.85v`) | 15 / 15 | 0 |

## `sw_full_l2` — Switching, IN 0 <-> vddl_val, 2n in OUT/VDDH/GND paths, 1.0 nF.

[Record](sw_full_l2/records/20270102-043141-213ae96.md) · [Measurements](sw_full_l2/corners/20270102-043141-213ae96/points.json)

[Terminal stress](sw_full_l2/corners/20270102-043141-213ae96/stress.csv) passes at 0/45 points. 1 unevaluable. **5 points with observed SOA.1 violations**. Largest peak 3.527 V VBD on `xopm` at `ff_-40c_3.15v`. 8812 peaks above model thresholds.

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `t_pd_r` | TIM.1 | > 0 ns, ≤ 20 ns | 20.074 ns (`ss_125c_2.85v`) | 43 / 45 | 1 |
| `t_pd_f` | TIM.1 | > 0 ns, ≤ 20 ns | 17.289 ns (`ss_125c_2.85v`) | 44 / 45 | 1 |
| `t_rise` | TIM.2 | > 0 ns, ≤ 18 ns | 16.07 ns (`ss_125c_2.85v`) | 44 / 45 | 1 |
| `t_fall` | TIM.3 | > 0 ns, ≤ 18 ns | 11.822 ns (`ss_125c_2.85v`) | 44 / 45 | 1 |
| `v_hi_gap` | TIM.4 | ≥ -0.05 V | -7.6109e-08 V (`ff_125c_2.85v`) | 44 / 45 | 1 |
| `v_lo` | TIM.4 | ≤ 0.05 V | 4.0852e-07 V (`ff_125c_2.85v`) | 44 / 45 | 1 |
| `dt_r` | DT.1 | ≥ 0.5 ns, ≤ 5 ns | 0.72362 ns (`ff_-40c_3.15v`) | 44 / 45 | 1 |
| `dt_f` | DT.1 | ≥ 0.5 ns, ≤ 5 ns | 0.52322 ns (`ff_-40c_3.15v`) | 44 / 45 | 1 |
| `out_min` | §1 excursion (G1) | ≥ -0.15 V | -0.4912 V (`ff_-40c_3.15v`) | 0 / 45 | 1 |
| `out_max_gap` | §1 excursion (G1) | ≤ 0.15 V | 0.37275 V (`sf_-40c_3.15v`) | 0 / 45 | 1 |
| `out_max` | §1 excursion (G1) | ≤ 3.3 V | 3.4685 V (`ff_-40c_3.15v`) | 37 / 45 | 1 |

## `sw_lim_l0` — Switching, IN 0.3*vddl_val <-> 0.7*vddl_val, 0 in OUT/VDDH/GND paths, 1.0 nF.

[Record](sw_lim_l0/records/20270102-043141-213ae96.md) · [Measurements](sw_lim_l0/corners/20270102-043141-213ae96/points.json)

[Terminal stress](sw_lim_l0/corners/20270102-043141-213ae96/stress.csv) passes at 45/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Largest peak 3.264 V VBD on `xlsp2` at `ff_125c_3.15v`. 7660 peaks above model thresholds.

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `t_pd_r` | TIM.1 | > 0 ns, ≤ 20 ns | 20.494 ns (`ss_-40c_2.85v`) | 44 / 45 | 0 |
| `t_pd_f` | TIM.1 | > 0 ns, ≤ 20 ns | 17.606 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `t_rise` | TIM.2 | > 0 ns, ≤ 18 ns | 13.893 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `t_fall` | TIM.3 | > 0 ns, ≤ 18 ns | 9.8198 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `v_hi_gap` | TIM.4 | ≥ -0.05 V | -7.6115e-08 V (`ff_125c_2.85v`) | 45 / 45 | 0 |
| `v_lo` | TIM.4 | ≤ 0.05 V | 4.0837e-07 V (`ff_125c_2.85v`) | 45 / 45 | 0 |
| `dt_r` | DT.1 | ≥ 0.5 ns, ≤ 5 ns | 0.66259 ns (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `dt_f` | DT.1 | ≥ 0.5 ns, ≤ 5 ns | 0.49711 ns (`ff_-40c_3.15v`) | 44 / 45 | 0 |
| `q_st_r` | ST.1 | ≤ 150 pC | 8.8744 pC (`ss_-40c_2.85v`) | 45 / 45 | 0 |
| `q_st_f` | ST.1 | ≤ 150 pC | 9.4131 pC (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `i_st_r` | ST.2 | ≤ 50 mA | 2.7996 mA (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `i_st_f` | ST.2 | ≤ 50 mA | 4.0034 mA (`sf_-40c_3.15v`) | 45 / 45 | 0 |
| `out_min` | §1 excursion (G1) | ≥ -0.15 V | -0.0052853 V (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `out_max_gap` | §1 excursion (G1) | ≤ 0.15 V | 0.0075323 V (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `out_max` | §1 excursion (G1) | ≤ 3.3 V | 3.1575 V (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `i_src` | DRV.1 | ≥ 150 mA | 259.23 mA (`ss_27c_2.85v`) | 15 / 15 | 0 |
| `i_sink` | DRV.2 | ≥ 200 mA | 371.04 mA (`ss_27c_2.85v`) | 15 / 15 | 0 |

## `sw_lim_l2` — Switching, IN 0.3*vddl_val <-> 0.7*vddl_val, 2n in OUT/VDDH/GND paths, 1.0 nF.

[Record](sw_lim_l2/records/20270102-043141-213ae96.md) · [Measurements](sw_lim_l2/corners/20270102-043141-213ae96/points.json)

[Terminal stress](sw_lim_l2/corners/20270102-043141-213ae96/stress.csv) passes at 0/45 points. 0 unevaluable. **5 points with observed SOA.1 violations**. Largest peak 3.634 V VBD on `xlsp2` at `ff_-40c_3.15v`. 9061 peaks above model thresholds.

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `t_pd_r` | TIM.1 | > 0 ns, ≤ 20 ns | 21.007 ns (`ss_-40c_2.85v`) | 43 / 45 | 0 |
| `t_pd_f` | TIM.1 | > 0 ns, ≤ 20 ns | 18.056 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `t_rise` | TIM.2 | > 0 ns, ≤ 18 ns | 16.07 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `t_fall` | TIM.3 | > 0 ns, ≤ 18 ns | 11.823 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `v_hi_gap` | TIM.4 | ≥ -0.05 V | -7.6115e-08 V (`ff_125c_2.85v`) | 45 / 45 | 0 |
| `v_lo` | TIM.4 | ≤ 0.05 V | 4.1061e-07 V (`ff_125c_2.85v`) | 45 / 45 | 0 |
| `dt_r` | DT.1 | ≥ 0.5 ns, ≤ 5 ns | 0.72842 ns (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `dt_f` | DT.1 | ≥ 0.5 ns, ≤ 5 ns | 0.5234 ns (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `out_min` | §1 excursion (G1) | ≥ -0.15 V | -0.49016 V (`ff_-40c_3.15v`) | 0 / 45 | 0 |
| `out_max_gap` | §1 excursion (G1) | ≤ 0.15 V | 0.37447 V (`tt_-40c_3.15v`) | 0 / 45 | 0 |
| `out_max` | §1 excursion (G1) | ≤ 3.3 V | 3.4761 V (`ff_-40c_3.15v`) | 37 / 45 | 0 |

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
