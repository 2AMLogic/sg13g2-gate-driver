# P45 grading summary (issue #3)

Derived from the newest record bundle of each experiment under `sim/<slug>/records/` (per-point logs, read by `sim/tools/summarize.py`). Ratified rows: the section-1 output excursion and SOA.1; every other row is a **proposed** target (spec status table). LL/NOM/HH are `VDDH`/`VDDL` = 2.85/1.08, 3.00/1.20, 3.15/1.32 V. The harness's generic +/-10 % supply check names 2.70/3.30 V, which the proposed SUP.2 window excludes.

## `iq` — Static VDDH and VDDL current with OUT open, both input states.

Record: `20270102-034604-6fc8d9a.md`; points: 45.

| Measurement | Spec row | Status | Limit | Worst (point) | Pass / graded |
|---|---|---|---|---|---|
| `iq_h_in0` | IQ.1 | proposed | <= 6e-05 | 2.07e-05 V (ff_27c_3.15v) | 15 / 15 |
| `iq_h_in1` | IQ.1 | proposed | <= 6e-05 | 2.07e-05 V (ff_27c_3.15v) | 15 / 15 |
| `iq_l_in0` | IQ.2 | proposed | <= 1e-05 | 3.03e-09 V (ff_27c_3.15v) | 15 / 15 |
| `iq_l_in1` | IQ.2 | proposed | <= 1e-05 | 4.32e-08 V (ff_27c_3.15v) | 15 / 15 |

## `seq_vddh_absent_toggle` — VDDH absent while the other rail cycles at 1 V/us; IN = 0 <-> 1.32 V at 1 MHz, 1 ns edges.

Record: `20270102-034604-6fc8d9a.md`; points: 45.

| Measurement | Spec row | Status | Limit | Worst (point) | Pass / graded |
|---|---|---|---|---|---|
| `out_max` | UVL.8 | proposed | <= 0.2 | 1.76e-09 V (ss_-40c_3.15v) | 45 / 45 |
| `i_in_pk` | IN.2 backfeed | proposed | <= 0.001 A | 41.5 uA (ff_27c_3.15v) | 45 / 45 |
| `i_h_pk` | IN.2 backfeed | proposed | <= 0.001 A | 25.9 uA (fs_-40c_3.15v) | 45 / 45 |
| `i_in_dc_on` | IN.2 backfeed | proposed | <= 5e-06 A | 0.0463 uA (ss_-40c_2.85v) | 45 / 45 |
| `i_in_dc_off` | IN.2 backfeed | proposed | <= 5e-06 A | 0.00404 uA (ff_125c_3.15v) | 45 / 45 |
| `i_h_dc_on` | IN.2 backfeed | proposed | <= 5e-06 A | 0.467 uA (ss_-40c_2.85v) | 45 / 45 |

## `seq_vddl_absent_hi` — VDDL absent while the other rail cycles at 1 V/us; IN = 1.32 V held.

Record: `20270102-034603-6fc8d9a.md`; points: 45.

| Measurement | Spec row | Status | Limit | Worst (point) | Pass / graded |
|---|---|---|---|---|---|
| `out_max` | UVL.8 | proposed | <= 0.2 | 0.00186 V (ss_-40c_3.15v) | 45 / 45 |
| `i_in_pk` | IN.2 backfeed | proposed | <= 0.001 A | 1.7e-05 uA (ff_125c_3.15v) | 45 / 45 |
| `i_l_pk` | IN.2 backfeed | proposed | <= 0.001 A | 0.0282 uA (ff_-40c_3.15v) | 45 / 45 |
| `i_in_dc_on` | IN.2 backfeed | proposed | <= 5e-06 A | 1.69e-05 uA (ff_125c_2.85v) | 45 / 45 |
| `i_in_dc_off` | IN.2 backfeed | proposed | <= 5e-06 A | 1.69e-05 uA (ff_125c_2.85v) | 45 / 45 |
| `i_l_dc_on` | IN.2 backfeed | proposed | <= 5e-06 A | 0.000209 uA (ss_27c_3.15v) | 45 / 45 |

## `seq_vddl_absent_toggle` — VDDL absent while the other rail cycles at 1 V/us; IN = 0 <-> 1.32 V at 1 MHz, 1 ns edges.

Record: `20270102-034603-6fc8d9a.md`; points: 45.

| Measurement | Spec row | Status | Limit | Worst (point) | Pass / graded |
|---|---|---|---|---|---|
| `out_max` | UVL.8 | proposed | <= 0.2 | 0.00186 V (ss_-40c_3.15v) | 45 / 45 |
| `i_in_pk` | IN.2 backfeed | proposed | <= 0.001 A | 1.42 uA (ss_125c_2.85v) | 45 / 45 |
| `i_l_pk` | IN.2 backfeed | proposed | <= 0.001 A | 0.836 uA (ff_-40c_3.15v) | 45 / 45 |
| `i_in_dc_on` | IN.2 backfeed | proposed | <= 5e-06 A | 0.00404 uA (ff_125c_2.85v) | 45 / 45 |
| `i_in_dc_off` | IN.2 backfeed | proposed | <= 5e-06 A | 0.00404 uA (ff_125c_3.15v) | 45 / 45 |
| `i_l_dc_on` | IN.2 backfeed | proposed | <= 5e-06 A | 0.00187 uA (ff_125c_2.85v) | 45 / 45 |

## `sw_full_l0` — Switching, IN 0 <-> vddl_val, 0 in OUT/VDDH/GND paths, 1.0 nF.

Record: `20270102-034603-6fc8d9a.md`; points: 45.

| Measurement | Spec row | Status | Limit | Worst (point) | Pass / graded |
|---|---|---|---|---|---|
| `t_pd_r` | TIM.1 | proposed | <= 2e-08 s | 19.7 ns (ss_125c_2.85v) | 45 / 45 |
| `t_pd_f` | TIM.1 | proposed | <= 2e-08 s | 16.8 ns (ss_125c_2.85v) | 45 / 45 |
| `t_rise` | TIM.2 | proposed | <= 1.8e-08 s | 13.9 ns (ss_125c_2.85v) | 45 / 45 |
| `t_fall` | TIM.3 | proposed | <= 1.8e-08 s | 9.82 ns (ss_125c_2.85v) | 45 / 45 |
| `v_hi_gap` | TIM.4 | proposed | >= -0.05 | -7.61e-08 V (ff_125c_2.85v) | 45 / 45 |
| `v_lo` | TIM.4 | proposed | <= 0.05 | 4.08e-07 V (ff_125c_2.85v) | 45 / 45 |
| `dt_r` | DT.1 | proposed | 5e-10 .. 5e-09 s | 0.662 ns (ff_-40c_3.15v) | 45 / 45 |
| `dt_f` | DT.1 | proposed | 5e-10 .. 5e-09 s | 0.496 ns (ff_-40c_3.15v) | 44 / 45 |
| `q_st_r` | ST.1 | proposed | <= 1.5e-10 | 17.3 pC (ff_-40c_3.15v) | 45 / 45 |
| `q_st_f` | ST.1 | proposed | <= 1.5e-10 | 18.8 pC (ff_-40c_3.15v) | 45 / 45 |
| `i_st_r` | ST.2 | proposed | <= 0.05 A | 2.78 mA (ff_-40c_3.15v) | 45 / 45 |
| `i_st_f` | ST.2 | proposed | <= 0.05 A | 3.79 mA (tt_-40c_3.15v) | 45 / 45 |
| `out_min` | section 1 output excursion | ratified | >= -0.15 | -0.00527 V (ff_-40c_3.15v) | 45 / 45 |
| `out_max_gap` | section 1 output excursion | ratified | <= 0.15 | 0.00756 V (ff_125c_3.15v) | 45 / 45 |

## `sw_full_l2` — Switching, IN 0 <-> vddl_val, 2n in OUT/VDDH/GND paths, 1.0 nF.

Record: `20270102-034604-6fc8d9a.md`; points: 45.

| Measurement | Spec row | Status | Limit | Worst (point) | Pass / graded |
|---|---|---|---|---|---|
| `t_pd_r` | TIM.1 | proposed | <= 2e-08 s | 20 ns (ss_125c_2.85v) | 45 / 45 |
| `t_pd_f` | TIM.1 | proposed | <= 2e-08 s | 17.2 ns (ss_125c_2.85v) | 45 / 45 |
| `t_rise` | TIM.2 | proposed | <= 1.8e-08 s | 13.9 ns (ss_125c_2.85v) | 45 / 45 |
| `t_fall` | TIM.3 | proposed | <= 1.8e-08 s | 2e+03 ns (tt_-40c_3.15v) | 26 / 45 |
| `v_hi_gap` | TIM.4 | proposed | >= -0.05 | -7.61e-08 V (ff_125c_2.85v) | 45 / 45 |
| `v_lo` | TIM.4 | proposed | <= 0.05 | 8.28e-07 V (ff_125c_3.15v) | 45 / 45 |
| `dt_r` | DT.1 | proposed | 5e-10 .. 5e-09 s | 0.718 ns (ff_-40c_3.15v) | 45 / 45 |
| `dt_f` | DT.1 | proposed | 5e-10 .. 5e-09 s | 0.514 ns (ff_-40c_3.15v) | 45 / 45 |
| `q_st_r` | ST.1 | proposed | <= 1.5e-10 | 24.4 pC (ff_27c_3.00v) | 45 / 45 |
| `q_st_f` | ST.1 | proposed | <= 1.5e-10 | 21.4 pC (fs_27c_2.85v) | 45 / 45 |
| `i_st_r` | ST.2 | proposed | <= 0.05 A | 992 uA (ss_-40c_2.85v) | 45 / 45 |
| `i_st_f` | ST.2 | proposed | <= 0.05 A | 3.53 mA (tt_-40c_3.00v) | 45 / 45 |
| `out_min` | section 1 output excursion | ratified | >= -0.15 | -0.27 V (ff_-40c_3.15v) | 33 / 45 |
| `out_max_gap` | section 1 output excursion | ratified | <= 0.15 | 0.268 V (ff_-40c_3.15v) | 16 / 45 |

## `sw_lim_l0` — Switching, IN 0.3*vddl_val <-> 0.7*vddl_val, 0 in OUT/VDDH/GND paths, 1.0 nF.

Record: `20270102-034604-6fc8d9a.md`; points: 45.

| Measurement | Spec row | Status | Limit | Worst (point) | Pass / graded |
|---|---|---|---|---|---|
| `t_pd_r` | TIM.1 | proposed | <= 2e-08 s | 20.5 ns (ss_-40c_2.85v) | 44 / 45 |
| `t_pd_f` | TIM.1 | proposed | <= 2e-08 s | 17.6 ns (ss_125c_2.85v) | 45 / 45 |
| `t_rise` | TIM.2 | proposed | <= 1.8e-08 s | 13.9 ns (ss_125c_2.85v) | 45 / 45 |
| `t_fall` | TIM.3 | proposed | <= 1.8e-08 s | 9.82 ns (ss_125c_2.85v) | 45 / 45 |
| `v_hi_gap` | TIM.4 | proposed | >= -0.05 | -7.61e-08 V (ff_125c_2.85v) | 45 / 45 |
| `v_lo` | TIM.4 | proposed | <= 0.05 | 4.08e-07 V (ff_125c_2.85v) | 45 / 45 |
| `dt_r` | DT.1 | proposed | 5e-10 .. 5e-09 s | 0.662 ns (ff_-40c_3.15v) | 45 / 45 |
| `dt_f` | DT.1 | proposed | 5e-10 .. 5e-09 s | 0.498 ns (ff_-40c_3.15v) | 44 / 45 |
| `q_st_r` | ST.1 | proposed | <= 1.5e-10 | 17.8 pC (ss_-40c_2.85v) | 45 / 45 |
| `q_st_f` | ST.1 | proposed | <= 1.5e-10 | 18.7 pC (ff_-40c_3.15v) | 45 / 45 |
| `i_st_r` | ST.2 | proposed | <= 0.05 A | 2.8 mA (ff_-40c_3.15v) | 45 / 45 |
| `i_st_f` | ST.2 | proposed | <= 0.05 A | 4 mA (sf_-40c_3.15v) | 45 / 45 |
| `out_min` | section 1 output excursion | ratified | >= -0.15 | -0.00528 V (ff_27c_3.15v) | 45 / 45 |
| `out_max_gap` | section 1 output excursion | ratified | <= 0.15 | 0.00753 V (ff_125c_3.15v) | 45 / 45 |

## `sw_lim_l2` — Switching, IN 0.3*vddl_val <-> 0.7*vddl_val, 2n in OUT/VDDH/GND paths, 1.0 nF.

Record: `20270102-034603-6fc8d9a.md`; points: 45.

| Measurement | Spec row | Status | Limit | Worst (point) | Pass / graded |
|---|---|---|---|---|---|
| `t_pd_r` | TIM.1 | proposed | <= 2e-08 s | 20.9 ns (ss_-40c_2.85v) | 43 / 45 |
| `t_pd_f` | TIM.1 | proposed | <= 2e-08 s | 17.9 ns (ss_125c_2.85v) | 45 / 45 |
| `t_rise` | TIM.2 | proposed | <= 1.8e-08 s | 497 ns (fs_-40c_3.15v) | 44 / 45 |
| `t_fall` | TIM.3 | proposed | <= 1.8e-08 s | 2e+03 ns (tt_-40c_3.15v) | 21 / 45 |
| `v_hi_gap` | TIM.4 | proposed | >= -0.05 | -7.61e-08 V (ff_125c_2.85v) | 45 / 45 |
| `v_lo` | TIM.4 | proposed | <= 0.05 | 1.31e-06 V (ff_125c_3.15v) | 45 / 45 |
| `dt_r` | DT.1 | proposed | 5e-10 .. 5e-09 s | 0.714 ns (ff_-40c_3.15v) | 45 / 45 |
| `dt_f` | DT.1 | proposed | 5e-10 .. 5e-09 s | 0.515 ns (ff_-40c_3.15v) | 45 / 45 |
| `q_st_r` | ST.1 | proposed | <= 1.5e-10 | 19.2 pC (tt_27c_2.85v) | 45 / 45 |
| `q_st_f` | ST.1 | proposed | <= 1.5e-10 | 736 pC (ff_-40c_3.15v) | 43 / 45 |
| `i_st_r` | ST.2 | proposed | <= 0.05 A | 918 uA (sf_-40c_2.85v) | 45 / 45 |
| `i_st_f` | ST.2 | proposed | <= 0.05 A | 447 mA (ff_-40c_3.15v) | 43 / 45 |
| `out_min` | section 1 output excursion | ratified | >= -0.15 | -0.27 V (ff_-40c_3.15v) | 33 / 45 |
| `out_max_gap` | section 1 output excursion | ratified | <= 0.15 | 0.332 V (ff_-40c_3.15v) | 13 / 45 |

## `uvh_hi` — VDDH UVLO threshold ramp at 1 V/ms, IN = VDDL (sustained high), 1.0 nF load.

Record: `20270102-034604-6fc8d9a.md`; points: 45.

| Measurement | Spec row | Status | Limit | Worst (point) | Pass / graded |
|---|---|---|---|---|---|
| `v_hr` | UVL.1 | proposed | 2.4 .. 2.7 | 1.99 V (ff_125c_3.00v) | 18 / 45 |
| `v_hf` | UVL.2 | proposed | 2.2 .. 2.55 | 1.9 V (ff_125c_3.00v) | 27 / 45 |
| `hyst` | UVL.3 | proposed | 0.12 .. 0.35 | 0.0871 V (ff_125c_3.00v) | 11 / 45 |
| `t_assert` | UVL.10 | proposed | <= 5e-07 s | 213 ns (ss_-40c_2.85v) | 45 / 45 |
| `t_compl` | UVL.1/UVL.4 release completion | proposed | <= 1e-05 s | 214 ns (ss_27c_3.15v) | 45 / 45 |
| `compl_min` | UVL.1/UVL.4 release completion | proposed | >= 0 | -1.36 V (ss_-40c_2.85v) | 43 / 45 |
| `vout_pre` | UVL.8 | proposed | <= 0.2 | 2.52 V (fs_-40c_3.15v) | 23 / 45 |
| `vout_post` | UVL.8 | proposed | <= 0.2 | 2.41 V (fs_125c_3.15v) | 20 / 45 |

## `uvh_lo` — VDDH UVLO threshold ramp at 1 V/ms, IN = 0.7 VDDL (logic-limit high), 1.0 nF load.

Record: `20270102-034603-6fc8d9a.md`; points: 45.

| Measurement | Spec row | Status | Limit | Worst (point) | Pass / graded |
|---|---|---|---|---|---|
| `v_hr` | UVL.1 | proposed | 2.4 .. 2.7 | 1.99 V (ff_125c_3.00v) | 16 / 43 |
| `v_hf` | UVL.2 | proposed | 2.2 .. 2.55 | 1.9 V (ff_125c_3.15v) | 24 / 42 |
| `hyst` | UVL.3 | proposed | 0.12 .. 0.35 | 0.087 V (ff_125c_3.00v) | 10 / 42 |
| `t_assert` | UVL.10 | proposed | <= 5e-07 s | 213 ns (ss_-40c_2.85v) | 42 / 42 |
| `t_compl` | UVL.1/UVL.4 release completion | proposed | <= 1e-05 s | 216 ns (ss_-40c_3.15v) | 43 / 43 |
| `compl_min` | UVL.1/UVL.4 release completion | proposed | >= 0 | -1.36 V (ss_-40c_2.85v) | 43 / 45 |
| `vout_pre` | UVL.8 | proposed | <= 0.2 | 2.56 V (tt_27c_3.15v) | 23 / 45 |
| `vout_post` | UVL.8 | proposed | <= 0.2 | 2.41 V (fs_125c_3.15v) | 20 / 45 |

## `uvl_07` — VDDL UVLO threshold ramp at 1 V/ms, IN = 0.7 VDDL(t), 1.0 nF load.

Record: `20270102-034602-6fc8d9a.md`; points: 45.

| Measurement | Spec row | Status | Limit | Worst (point) | Pass / graded |
|---|---|---|---|---|---|
| `v_hr` | UVL.4 | proposed | 0.85 .. 1 | 0.809 V (ff_125c_2.85v) | 36 / 45 |
| `v_hf` | UVL.5 | proposed | 0.7 .. 0.88 | 0.52 V (ff_125c_2.85v) | 33 / 45 |
| `hyst` | UVL.6 | proposed | 0.12 .. 0.25 | 0.304 V (ff_125c_3.15v) | 39 / 45 |
| `t_assert` | UVL.10 | proposed | <= 5e-07 s | 220 ns (ff_125c_3.15v) | 45 / 45 |
| `t_compl` | UVL.1/UVL.4 release completion | proposed | <= 1e-05 s | 224 ns (ff_125c_3.15v) | 45 / 45 |
| `compl_min` | UVL.1/UVL.4 release completion | proposed | >= 0 | -1.43 V (sf_-40c_2.85v) | 41 / 45 |
| `vout_pre` | UVL.8 | proposed | <= 0.2 | 3.18 V (ff_125c_3.15v) | 43 / 45 |
| `vout_post` | UVL.8 | proposed | <= 0.2 | 3.15 V (ff_125c_3.15v) | 44 / 45 |

## `uvl_track` — VDDL UVLO threshold ramp at 1 V/ms, IN = VDDL(t), 1.0 nF load.

Record: `20270102-040529-6fc8d9a.md`; points: 45.

| Measurement | Spec row | Status | Limit | Worst (point) | Pass / graded |
|---|---|---|---|---|---|
| `v_hr` | UVL.4 | proposed | 0.85 .. 1 | 0.701 V (tt_125c_3.15v) | 34 / 45 |
| `v_hf` | UVL.5 | proposed | 0.7 .. 0.88 | 0.52 V (ff_125c_2.85v) | 32 / 44 |
| `hyst` | UVL.6 | proposed | 0.12 .. 0.25 | 0.0398 V (tt_125c_3.15v) | 35 / 44 |
| `t_assert` | UVL.10 | proposed | <= 5e-07 s | 220 ns (ff_125c_3.15v) | 44 / 44 |
| `t_compl` | UVL.1/UVL.4 release completion | proposed | <= 1e-05 s | 1.75e+05 ns (tt_125c_3.15v) | 44 / 45 |
| `compl_min` | UVL.1/UVL.4 release completion | proposed | >= 0 | -1.43 V (sf_-40c_2.85v) | 42 / 45 |
| `vout_pre` | UVL.8 | proposed | <= 0.2 | 3.15 V (ff_125c_3.15v) | 41 / 45 |
| `vout_post` | UVL.8 | proposed | <= 0.2 | 3.15 V (ff_125c_3.15v) | 44 / 45 |

