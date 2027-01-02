# P45 grading summary (part of issue #3)

[Every point, value, unit, limit and verdict](p45-points.csv). The grid pairs VDDH/VDDL at 2.85/1.08, 3.00/1.20 and 3.15/1.32 V. Each MOS corner applies to both libraries. The generic harness also expects 2.70 and 3.30 V, outside proposed SUP.2.

All functional limits below are **proposed**, including the §1 transient ceiling. IQ and DRV are graded only at 27 °C. Inductive DRV and ST results are diagnostic. Missing or invalid required data fail and stay in the denominator. Worst values are the measured values closest to or furthest beyond a bound.

Every switching run uses the §2 maximum step of 100 ps, at 0 nH and in the five §5 lead setups: 2 nH or 1 nH in all three leads, and 2 nH in OUT (`lo2`), VDDH (`lh2`) or GND (`lg2`) alone. [Switching and backfeed convergence](current-convergence.md) compares both methods at selected limits and extrema. Signed current ranges are diagnostic. The grade uses positive off-leg current for ST and magnitude for IN.2.

Only SOA.1 at its published polarity, geometry and temperature is ratified. Other terminal limits are proposed. Model flags use the PSP103 warning thresholds independently of stress grades. The JSON files retain simulator diagnostics.

**Missing rating (IN.2, G7).** This repo has no sourced pulsed or continuous injection rating for these devices, so the IN and absent-rail currents are graded only against the proposed §3 design targets. The comparison with a sourced rating is not done.

## Misses

62 benches, 2790 simulations. Every graded row that does not pass at all its points is listed here. Limits are unchanged.

| Bench | Measurement | Proposed row | Limit | Worst measured (point) | Verdict |
|---|---|---|---|---|---|
| `pwr_both_ms_hi` | `vout_uv` | UVL.8 | ≤ 0.2 V | 2.725 V (`ss_-40c_3.15v`) | FAIL at 45 / 45 |
| `pwr_both_ms_hi` | `t_assert` | UVL.10 | ≤ 500 ns | 61222 ns (`fs_125c_3.15v`) | FAIL at 45 / 45 |
| `pwr_both_ms_hi7` | `vout_uv` | UVL.8 | ≤ 0.2 V | 2.725 V (`ss_-40c_3.15v`) | FAIL at 45 / 45 |
| `pwr_both_ms_hi7` | `t_assert` | UVL.10 | ≤ 500 ns | 61222 ns (`fs_125c_3.15v`) | FAIL at 45 / 45 |
| `sw_full_l1` | `dt_f` | DT.1 | ≥ 0.5 ns, ≤ 5 ns | 0.49246 ns (`ff_-40c_3.15v`) | FAIL at 1 / 45 |
| `sw_full_l2` | `out_min` | §1 excursion (G1) | ≥ -0.15 V | -0.15537 V (`fs_-40c_3.15v`) | FAIL at 1 / 45 |
| `sw_lim_l1` | `dt_f` | DT.1 | ≥ 0.5 ns, ≤ 5 ns | 0.4924 ns (`ff_-40c_3.15v`) | FAIL at 1 / 45 |
| `sw_lim_l2` | `out_min` | §1 excursion (G1) | ≥ -0.15 V | -0.15535 V (`fs_-40c_3.15v`) | FAIL at 1 / 45 |
| `uvh_hi` | `v_hr` | UVL.1 | ≥ 2.4 V, ≤ 2.7 V | 2.2354 V (`ff_125c_2.85v`) | FAIL at 18 / 45 |
| `uvh_hi` | `v_hf` | UVL.2 | ≥ 2.2 V, ≤ 2.55 V | 2.0213 V (`ff_125c_3.00v`) | FAIL at 18 / 45 |
| `uvh_lo` | `v_hr` | UVL.1 | ≥ 2.4 V, ≤ 2.7 V | 2.2354 V (`ff_125c_2.85v`) | FAIL at 18 / 45 |
| `uvh_lo` | `v_hf` | UVL.2 | ≥ 2.2 V, ≤ 2.55 V | 2.0213 V (`ff_125c_2.85v`) | FAIL at 18 / 45 |
| `uvl_07` | `v_hr` | UVL.4 | ≥ 0.85 V, ≤ 1 V | 1.022 V (`ss_-40c_3.15v`) | FAIL at 4 / 45 |
| `uvl_07` | `v_hf` | UVL.5 | ≥ 0.7 V, ≤ 0.88 V | 0.89698 V (`ss_-40c_3.15v`) | FAIL at 3 / 45 |
| `uvl_07` | `hyst` | UVL.6 | ≥ 0.12 V, ≤ 0.25 V | 0.11456 V (`fs_-40c_2.85v`) | FAIL at 6 / 45 |
| `uvl_07_on` | `v_hr` | UVL.4 | ≥ 0.85 V, ≤ 1 V | 1.022 V (`ss_-40c_3.15v`) | FAIL at 4 / 45 |
| `uvl_07_on` | `v_hf` | UVL.5 | ≥ 0.7 V, ≤ 0.88 V | 0.89698 V (`ss_-40c_3.15v`) | FAIL at 3 / 45 |
| `uvl_07_on` | `hyst` | UVL.6 | ≥ 0.12 V, ≤ 0.25 V | 0.11456 V (`fs_-40c_2.85v`) | FAIL at 6 / 45 |
| `uvl_track` | `v_hr` | UVL.4 | ≥ 0.85 V, ≤ 1 V | 1.022 V (`ss_-40c_3.15v`) | FAIL at 4 / 45 |
| `uvl_track` | `v_hf` | UVL.5 | ≥ 0.7 V, ≤ 0.88 V | 0.89698 V (`ss_-40c_3.15v`) | FAIL at 3 / 45 |
| `uvl_track` | `hyst` | UVL.6 | ≥ 0.12 V, ≤ 0.25 V | 0.11456 V (`fs_-40c_2.85v`) | FAIL at 6 / 45 |
| `uvl_track_on` | `v_hr` | UVL.4 | ≥ 0.85 V, ≤ 1 V | 1.022 V (`ss_-40c_3.15v`) | FAIL at 4 / 45 |
| `uvl_track_on` | `v_hf` | UVL.5 | ≥ 0.7 V, ≤ 0.88 V | 0.89698 V (`ss_-40c_3.15v`) | FAIL at 3 / 45 |
| `uvl_track_on` | `hyst` | UVL.6 | ≥ 0.12 V, ≤ 0.25 V | 0.11456 V (`fs_-40c_2.85v`) | FAIL at 6 / 45 |

| Bench | Stress row | Status | Points failing | Devices |
|---|---|---|---|---|
| `hold_5ma` | SOA.7 | proposed | 3 | `xiip2` |
| `pwr_both_ms_hi` | SOA.5 | proposed | 1 | `xbbp4` |
| `pwr_both_ms_hi` | SOA.7 | proposed | 6 | `xbbp4` |
| `pwr_both_ms_hi7` | SOA.5 | proposed | 1 | `xbbp4` |
| `pwr_both_ms_hi7` | SOA.7 | proposed | 6 | `xbbp4` |
| `pwr_both_ms_lo` | SOA.7 | proposed | 23 | `xbbp4`, `xng4m`, `xng4n`, `xpg3m`, `xpg3n` |
| `pwr_both_ms_lo3` | SOA.7 | proposed | 23 | `xbbp4`, `xng4m`, `xng4n`, `xpg3m`, `xpg3n` |
| `pwr_both_us_hi` | SOA.5 | proposed | 9 | `xbbp4` |
| `pwr_both_us_hi` | SOA.7 | proposed | 30 | `xbbp3`, `xbbp4`, `xlsp1`, `xng4p`, `xng4q`, `xundp`, `xundq` |
| `pwr_both_us_hi7` | SOA.5 | proposed | 9 | `xbbp4` |
| `pwr_both_us_hi7` | SOA.7 | proposed | 30 | `xbbp3`, `xbbp4`, `xlsp1`, `xng4p`, `xng4q`, `xundp`, `xundq` |
| `pwr_both_us_lo` | SOA.7 | proposed | 30 | `xbbp3`, `xbbp4`, `xlsp1`, `xng4m`, `xng4n`, `xng4p`, `xng4q`, `xpg3m`, `xpg3n`, `xundp`, `xundq` |
| `pwr_both_us_lo3` | SOA.7 | proposed | 30 | `xbbp3`, `xbbp4`, `xiip1`, `xlsp1`, `xng4m`, `xng4n`, `xng4p`, `xng4q`, `xpg3m`, `xpg3n`, `xundp`, `xundq` |
| `pwr_both_us_tog` | SOA.2 | proposed | 1 | `xbbp1`, `xlsp2` |
| `pwr_both_us_tog` | SOA.3 | proposed | 1 | `xbbp1`, `xlsp2` |
| `pwr_both_us_tog` | SOA.5 | proposed | 1 | `xlsp1` |
| `pwr_both_us_tog` | SOA.6 | proposed | 1 | `xlsp1` |
| `pwr_both_us_tog` | SOA.7 | proposed | 30 | `xbbp3`, `xbbp4`, `xiip1`, `xiip2`, `xlsp1`, `xng4m`, `xng4n`, `xng4p`, `xng4q`, `xpg3m`, `xpg3n`, `xundp`, `xundq` |
| `pwr_both_us_tog37` | SOA.7 | proposed | 30 | `xbbp3`, `xbbp4`, `xiip1`, `xlsp1`, `xng4m`, `xng4n`, `xng4p`, `xng4q`, `xpg3m`, `xpg3n`, `xundp`, `xundq` |
| `pwr_hfirst_ms_hi` | SOA.7 | proposed | 6 | `xbbp1`, `xbbp2` |
| `pwr_hfirst_ms_hi7` | SOA.7 | proposed | 6 | `xbbp1`, `xbbp2` |
| `pwr_hfirst_ms_lo` | SOA.7 | proposed | 15 | `xbbp3`, `xbbp4`, `xlsp1`, `xng4m`, `xng4n`, `xpg3m`, `xpg3n` |
| `pwr_hfirst_ms_lo3` | SOA.7 | proposed | 15 | `xbbp3`, `xbbp4`, `xlsp1`, `xng4m`, `xng4n`, `xpg3m`, `xpg3n` |
| `pwr_hfirst_us_hi` | SOA.5 | proposed | 4 | `xpg3n` |
| `pwr_hfirst_us_hi` | SOA.7 | proposed | 33 | `xbbp1`, `xbbp2`, `xiip2`, `xng4p`, `xng4q`, `xundp`, `xundq` |
| `pwr_hfirst_us_hi7` | SOA.5 | proposed | 4 | `xpg3n` |
| `pwr_hfirst_us_hi7` | SOA.7 | proposed | 33 | `xbbp1`, `xbbp2`, `xiip2`, `xng4p`, `xng4q`, `xundp`, `xundq` |
| `pwr_hfirst_us_lo` | SOA.5 | proposed | 4 | `xpg3n` |
| `pwr_hfirst_us_lo` | SOA.7 | proposed | 33 | `xbbp3`, `xbbp4`, `xiip2`, `xlsp1`, `xng4m`, `xng4n`, `xng4p`, `xng4q`, `xpg3m`, `xpg3n`, `xundp`, `xundq` |
| `pwr_hfirst_us_lo3` | SOA.5 | proposed | 4 | `xpg3n` |
| `pwr_hfirst_us_lo3` | SOA.7 | proposed | 33 | `xbbp3`, `xbbp4`, `xiip1`, `xiip2`, `xlsp1`, `xng4m`, `xng4n`, `xng4p`, `xng4q`, `xpg3m`, `xpg3n`, `xundp`, `xundq` |
| `pwr_hfirst_us_tog` | SOA.2 | proposed | 1 | `xbbp1`, `xlsp2` |
| `pwr_hfirst_us_tog` | SOA.3 | proposed | 1 | `xbbp1`, `xlsp2` |
| `pwr_hfirst_us_tog` | SOA.5 | proposed | 5 | `xlsp1`, `xpg3n` |
| `pwr_hfirst_us_tog` | SOA.6 | proposed | 1 | `xlsp1` |
| `pwr_hfirst_us_tog` | SOA.7 | proposed | 32 | `xbbp3`, `xbbp4`, `xiip1`, `xiip2`, `xlsa`, `xlsn1`, `xlsn3`, `xlsp1`, `xng4m`, `xng4n`, `xng4p`, `xng4q`, `xpg3m`, `xpg3n`, `xundp`, `xundq` |
| `pwr_hfirst_us_tog37` | SOA.5 | proposed | 4 | `xpg3n` |
| `pwr_hfirst_us_tog37` | SOA.7 | proposed | 32 | `xbbp3`, `xbbp4`, `xiip1`, `xiip2`, `xlsa`, `xlsn1`, `xlsn3`, `xlsp1`, `xng4m`, `xng4n`, `xng4p`, `xng4q`, `xpg3m`, `xpg3n`, `xundp`, `xundq` |
| `pwr_lfirst_ms_hi` | SOA.5 | proposed | 1 | `xbbp4` |
| `pwr_lfirst_ms_hi` | SOA.7 | proposed | 6 | `xbbp4` |
| `pwr_lfirst_ms_hi7` | SOA.5 | proposed | 1 | `xbbp4` |
| `pwr_lfirst_ms_hi7` | SOA.7 | proposed | 6 | `xbbp4` |
| `pwr_lfirst_ms_lo` | SOA.5 | proposed | 25 | `xng4n`, `xpg3n` |
| `pwr_lfirst_ms_lo` | SOA.7 | proposed | 30 | `xbbp4`, `xng4m`, `xng4n`, `xpg3m`, `xpg3n` |
| `pwr_lfirst_ms_lo3` | SOA.5 | proposed | 25 | `xng4n`, `xpg3n` |
| `pwr_lfirst_ms_lo3` | SOA.7 | proposed | 30 | `xbbp4`, `xng4m`, `xng4n`, `xpg3m`, `xpg3n` |
| `pwr_lfirst_us_hi` | SOA.5 | proposed | 9 | `xbbp4` |
| `pwr_lfirst_us_hi` | SOA.7 | proposed | 30 | `xbbp3`, `xbbp4`, `xiin2`, `xlsp1`, `xng4p`, `xng4q`, `xundp`, `xundq` |
| `pwr_lfirst_us_hi7` | SOA.5 | proposed | 9 | `xbbp4` |
| `pwr_lfirst_us_hi7` | SOA.7 | proposed | 30 | `xbbp3`, `xbbp4`, `xiin2`, `xlsp1`, `xng4p`, `xng4q`, `xundp`, `xundq` |
| `pwr_lfirst_us_lo` | SOA.5 | proposed | 25 | `xng4n`, `xpg3n` |
| `pwr_lfirst_us_lo` | SOA.7 | proposed | 30 | `xbbp3`, `xbbp4`, `xlsp1`, `xng4m`, `xng4n`, `xng4p`, `xng4q`, `xpg3m`, `xpg3n`, `xundp`, `xundq` |
| `pwr_lfirst_us_lo3` | SOA.5 | proposed | 25 | `xng4n`, `xpg3n` |
| `pwr_lfirst_us_lo3` | SOA.7 | proposed | 30 | `xbbp3`, `xbbp4`, `xiip1`, `xlsp1`, `xng4m`, `xng4n`, `xng4p`, `xng4q`, `xpg3m`, `xpg3n`, `xundp`, `xundq` |
| `pwr_lfirst_us_tog` | SOA.2 | proposed | 1 | `xbbp1`, `xlsp2` |
| `pwr_lfirst_us_tog` | SOA.3 | proposed | 1 | `xbbp1`, `xlsp2` |
| `pwr_lfirst_us_tog` | SOA.5 | proposed | 20 | `xlsp1`, `xng4n`, `xpg3n` |
| `pwr_lfirst_us_tog` | SOA.6 | proposed | 1 | `xlsp1` |
| `pwr_lfirst_us_tog` | SOA.7 | proposed | 30 | `xbbp3`, `xbbp4`, `xiin2`, `xiip1`, `xlsa`, `xlsn1`, `xlsn3`, `xlsp1`, `xng4m`, `xng4n`, `xng4p`, `xng4q`, `xpg3m`, `xpg3n`, `xundp`, `xundq` |
| `pwr_lfirst_us_tog37` | SOA.5 | proposed | 20 | `xng4n`, `xpg3n` |
| `pwr_lfirst_us_tog37` | SOA.7 | proposed | 30 | `xbbp3`, `xbbp4`, `xiin2`, `xiip1`, `xiip2`, `xlsp1`, `xng4m`, `xng4n`, `xng4p`, `xng4q`, `xpg3m`, `xpg3n`, `xundp`, `xundq` |
| `seq_vddh_absent_toggle` | SOA.7 | proposed | 5 | `xlsa`, `xlsn1`, `xlsn3` |
| `seq_vddl_absent_hi` | SOA.5 | proposed | 4 | `xpg3n` |
| `seq_vddl_absent_hi` | SOA.7 | proposed | 30 | `xbbp3`, `xbbp4`, `xlsp1`, `xng4p`, `xng4q`, `xundp`, `xundq` |
| `seq_vddl_absent_hi_ms` | SOA.7 | proposed | 6 | `xbbp4` |
| `seq_vddl_absent_lo` | SOA.5 | proposed | 4 | `xpg3n` |
| `seq_vddl_absent_lo` | SOA.7 | proposed | 30 | `xbbp3`, `xbbp4`, `xiip2`, `xlsp1`, `xng4p`, `xng4q`, `xundp`, `xundq` |
| `seq_vddl_absent_lo_ms` | SOA.7 | proposed | 6 | `xbbp4` |
| `seq_vddl_absent_toggle` | SOA.5 | proposed | 4 | `xpg3n` |
| `seq_vddl_absent_toggle` | SOA.7 | proposed | 31 | `xbbp3`, `xbbp4`, `xlsp1`, `xng4p`, `xng4q`, `xundp`, `xundq` |
| `step_vddh_07` | SOA.5 | proposed | 9 | `xbbp4` |
| `step_vddh_hi` | SOA.5 | proposed | 9 | `xbbp4` |
| `sw_full_l0` | SOA.2 | proposed | 1 | `xbbp1`, `xlsp2` |
| `sw_full_l0` | SOA.3 | proposed | 1 | `xbbn1`, `xbbp1`, `xlsp2` |
| `sw_full_l0` | SOA.5 | proposed | 1 | `xlsp1` |
| `sw_full_l0` | SOA.6 | proposed | 1 | `xlsp1` |
| `sw_full_l1` | SOA.2 | proposed | 1 | `xbbp1`, `xlsp2` |
| `sw_full_l1` | SOA.3 | proposed | 1 | `xbbp1`, `xlsp2` |
| `sw_full_l1` | SOA.5 | proposed | 1 | `xlsp1` |
| `sw_full_l1` | SOA.6 | proposed | 1 | `xlsp1` |
| `sw_full_lh2` | SOA.2 | proposed | 1 | `xbbp1`, `xlsp2` |
| `sw_full_lh2` | SOA.3 | proposed | 1 | `xbbn1`, `xbbp1`, `xlsp2` |
| `sw_full_lh2` | SOA.5 | proposed | 2 | `xlsp1`, `xng4p`, `xng4q` |
| `sw_full_lh2` | SOA.6 | proposed | 2 | `xlsp1`, `xng4p`, `xng4q` |
| `sw_full_lo2` | SOA.2 | proposed | 1 | `xbbp1`, `xlsp2` |
| `sw_full_lo2` | SOA.3 | proposed | 1 | `xbbn1`, `xbbp1`, `xlsp2` |
| `sw_full_lo2` | SOA.5 | proposed | 1 | `xlsp1` |
| `sw_full_lo2` | SOA.6 | proposed | 1 | `xlsp1` |
| `sw_lim_lh2` | SOA.5 | proposed | 1 | `xng4p`, `xng4q` |
| `sw_lim_lh2` | SOA.6 | proposed | 1 | `xng4p`, `xng4q` |
| `uvh_hi` | SOA.5 | proposed | 1 | `xbbp4` |
| `uvh_hi` | SOA.7 | proposed | 6 | `xbbp1`, `xbbp2` |
| `uvh_lo` | SOA.5 | proposed | 1 | `xbbp4` |
| `uvh_lo` | SOA.7 | proposed | 6 | `xbbp1`, `xbbp2` |
| `uvl_07_on` | SOA.7 | proposed | 6 | `xiin1` |
| `uvl_track_on` | SOA.7 | proposed | 6 | `xiin1` |

## Shifter latch state left by VDDL = 0

Each VDDL ramp runs twice, with the latch forced to opposite states at the start.

- `uvl_track` against `uvl_track_on`: OUT release differs by at most 0.0463 µV and assertion by at most 0.0365 µV over all 45 points.
- `uvl_07` against `uvl_07_on`: OUT release differs by at most 0.0391 µV and assertion by at most 0.0556 µV over all 45 points.

## `hold_5ma` — 5 mA forced into OUT in six undervoltage rail states, IN low then high in each.

[Record](hold_5ma/records/20270102-105031-1307b53.md) · [Measurements](hold_5ma/corners/20270102-105031-1307b53/points.json)

[Terminal stress](hold_5ma/corners/20270102-105031-1307b53/stress.csv) passes at 42/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Separately, 4826 peaks exceed the PSP103 warning thresholds and the simulator log holds warnings at 0 points.

| Stress row | Status | Worst signed case | Limit | Points failing |
|---|---|---|---|---|
| SOA.1 | ratified | +3.1999 V VGS on `xlsn4` (`ff_27c_3.15v`) | 3.30 V | 0 |
| SOA.2 | proposed | +3.2040 V VGS on `xlsn4` (`ff_125c_3.15v`) | 3.30 V | 0 |
| SOA.3 | proposed | -3.2048 V VGD on `xlsp1` (`ff_125c_3.15v`) | 3.30 V | 0 |
| SOA.4 | proposed | +3.2040 V VDS on `xlsn3` (`ff_125c_3.15v`) | 3.30 V | 0 |
| SOA.5 | proposed | +3.2985 V VDS on `xpg3n` (`ff_-40c_3.15v`) | 3.30 V | 0 |
| SOA.6 | proposed | -3.2040 V VBD on `xlsn1` (`ff_125c_3.15v`) | 3.30 V | 0 |
| SOA.7 | proposed | -0.3203 V VBD on `xiip2` (`ss_-40c_2.85v`) | 0.30 V | 3 |
| SOA.9 | proposed | +1.3200 V VGS on `xiip1` (`tt_-40c_2.85v`) | 1.65 V | 0 |

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `v_hold_1_lo` | UVL.9 | ≤ 0.2 V | 0.026719 V (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `v_hold_1_hi` | UVL.9 | ≤ 0.2 V | 0.026719 V (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `v_hold_2_lo` | UVL.9 | ≤ 0.2 V | 0.026719 V (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `v_hold_2_hi` | UVL.9 | ≤ 0.2 V | 0.026719 V (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `v_hold_3_lo` | UVL.9 | ≤ 0.2 V | 0.020584 V (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `v_hold_3_hi` | UVL.9 | ≤ 0.2 V | 0.020584 V (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `v_hold_4_lo` | UVL.9 | ≤ 0.2 V | 0.020584 V (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `v_hold_4_hi` | UVL.9 | ≤ 0.2 V | 0.020584 V (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `v_hold_5_lo` | UVL.9 | ≤ 0.2 V | 0.026719 V (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `v_hold_5_hi` | UVL.9 | ≤ 0.2 V | 0.026719 V (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `v_hold_6_lo` | UVL.9 | ≤ 0.2 V | 0.023609 V (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `v_hold_6_hi` | UVL.9 | ≤ 0.2 V | 0.023609 V (`ss_125c_2.85v`) | 45 / 45 | 0 |

## `iq` — Static VDDH and VDDL current with OUT open, both input states.

[Record](iq/records/20270102-102034-3fc176c.md) · [Measurements](iq/corners/20270102-102034-3fc176c/points.json)

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `iq_h_in0` | IQ.1 | ≤ 60 µA | 18.837 µA (`ff_27c_3.15v`) | 15 / 15 | 0 |
| `iq_h_in1` | IQ.1 | ≤ 60 µA | 18.832 µA (`ff_27c_3.15v`) | 15 / 15 | 0 |
| `iq_l_in0` | IQ.2 | ≤ 10 µA | 5.789 nA (`ff_27c_3.15v`) | 15 / 15 | 0 |
| `iq_l_in1` | IQ.2 | ≤ 10 µA | 5.2979 nA (`ff_27c_3.15v`) | 15 / 15 | 0 |

## `pwr_both_ms_hi` — Startup and shutdown at 1 V/ms, both rails together, IN = 1 VDDL(t), 1.0 nF load.

[Record](pwr_both_ms_hi/records/20270102-114326-5f99ce5.md) · [Measurements](pwr_both_ms_hi/corners/20270102-114326-5f99ce5/points.json)

[Terminal stress](pwr_both_ms_hi/corners/20270102-114326-5f99ce5/stress.csv) passes at 39/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Separately, 4707 peaks exceed the PSP103 warning thresholds and the simulator log holds warnings at 0 points.

| Stress row | Status | Worst signed case | Limit | Points failing |
|---|---|---|---|---|
| SOA.1 | ratified | -3.1500 V VGS on `xopm` (`ss_27c_3.15v`) | 3.30 V | 0 |
| SOA.2 | proposed | -3.1500 V VGS on `xopm` (`ss_-40c_3.15v`) | 3.30 V | 0 |
| SOA.3 | proposed | -3.1500 V VGD on `xopm` (`ss_27c_3.15v`) | 3.30 V | 0 |
| SOA.4 | proposed | -3.1572 V VDS on `xbbp4` (`fs_27c_3.15v`) | 3.30 V | 0 |
| SOA.5 | proposed | -3.3198 V VDS on `xbbp4` (`ss_-40c_3.15v`) | 3.30 V | 1 |
| SOA.6 | proposed | -3.1500 V VBD on `xclm` (`ss_125c_3.15v`) | 3.30 V | 0 |
| SOA.7 | proposed | -0.3105 V VBD on `xbbp4` (`ss_-40c_3.15v`) | 0.30 V | 6 |
| SOA.9 | proposed | -0.0911 V VGS on `xiin2` (`ss_-40c_3.15v`) | 1.65 V | 0 |

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `vout_uv` | UVL.8 | ≤ 0.2 V | 2.725 V (`ss_-40c_3.15v`) | 0 / 45 | 0 |
| `t_assert` | UVL.10 | ≤ 500 ns | 61222 ns (`fs_125c_3.15v`) | 0 / 45 | 0 |
| `t_follow` | UVL.11 | ≤ 10000 ns | 0 ns (`tt_-40c_2.85v`) | 45 / 45 | 0 |
| `v_hi_gap` | UVL.7 | ≥ -0.05 V | -1.4409e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |

## `pwr_both_ms_hi7` — Startup and shutdown at 1 V/ms, both rails together, IN = 0.7 VDDL(t), 1.0 nF load.

[Record](pwr_both_ms_hi7/records/20270102-114327-5f99ce5.md) · [Measurements](pwr_both_ms_hi7/corners/20270102-114327-5f99ce5/points.json)

[Terminal stress](pwr_both_ms_hi7/corners/20270102-114327-5f99ce5/stress.csv) passes at 39/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Separately, 4708 peaks exceed the PSP103 warning thresholds and the simulator log holds warnings at 0 points.

| Stress row | Status | Worst signed case | Limit | Points failing |
|---|---|---|---|---|
| SOA.1 | ratified | -3.1500 V VGS on `xopm` (`ss_27c_3.15v`) | 3.30 V | 0 |
| SOA.2 | proposed | -3.1500 V VGS on `xopm` (`tt_-40c_3.15v`) | 3.30 V | 0 |
| SOA.3 | proposed | -3.1500 V VGD on `xopm` (`ss_27c_3.15v`) | 3.30 V | 0 |
| SOA.4 | proposed | -3.1572 V VDS on `xbbp4` (`fs_27c_3.15v`) | 3.30 V | 0 |
| SOA.5 | proposed | -3.3198 V VDS on `xbbp4` (`ss_-40c_3.15v`) | 3.30 V | 1 |
| SOA.6 | proposed | -3.1500 V VBD on `xonm` (`ss_27c_3.15v`) | 3.30 V | 0 |
| SOA.7 | proposed | -0.3105 V VBD on `xbbp4` (`ss_-40c_3.15v`) | 0.30 V | 6 |
| SOA.9 | proposed | -0.1146 V VGS on `xiin2` (`ss_-40c_3.00v`) | 1.65 V | 0 |

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `vout_uv` | UVL.8 | ≤ 0.2 V | 2.725 V (`ss_-40c_3.15v`) | 0 / 45 | 0 |
| `t_assert` | UVL.10 | ≤ 500 ns | 61222 ns (`fs_125c_3.15v`) | 0 / 45 | 0 |
| `t_follow` | UVL.11 | ≤ 10000 ns | 0 ns (`tt_-40c_2.85v`) | 45 / 45 | 0 |
| `v_hi_gap` | UVL.7 | ≥ -0.05 V | -1.4409e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |

## `pwr_both_ms_lo` — Startup and shutdown at 1 V/ms, both rails together, IN = 0 VDDL(t), 1.0 nF load.

[Record](pwr_both_ms_lo/records/20270102-114327-5f99ce5.md) · [Measurements](pwr_both_ms_lo/corners/20270102-114327-5f99ce5/points.json)

[Terminal stress](pwr_both_ms_lo/corners/20270102-114327-5f99ce5/stress.csv) passes at 22/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Separately, 3372 peaks exceed the PSP103 warning thresholds and the simulator log holds warnings at 0 points.

| Stress row | Status | Worst signed case | Limit | Points failing |
|---|---|---|---|---|
| SOA.1 | ratified | +3.1500 V VGS on `xonm` (`ss_27c_3.15v`) | 3.30 V | 0 |
| SOA.2 | proposed | +3.1500 V VGS on `xonm` (`fs_-40c_3.15v`) | 3.30 V | 0 |
| SOA.3 | proposed | +3.1500 V VGD on `xonm` (`ss_27c_3.15v`) | 3.30 V | 0 |
| SOA.4 | proposed | -3.1587 V VDS on `xbbp2` (`sf_-40c_3.15v`) | 3.30 V | 0 |
| SOA.5 | proposed | -3.1688 V VDS on `xbbp2` (`fs_-40c_3.15v`) | 3.30 V | 0 |
| SOA.6 | proposed | -3.1500 V VBD on `xng4n` (`ss_27c_3.15v`) | 3.30 V | 0 |
| SOA.7 | proposed | +0.3374 V VBS on `xng4n` (`sf_-40c_3.15v`) | 0.30 V | 23 |
| SOA.9 | proposed | +0.1449 V VGS on `xiip2` (`ss_-40c_3.15v`) | 1.65 V | 0 |

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `vout_uv` | UVL.8 | ≤ 0.2 V | 0.015494 V (`sf_125c_3.00v`) | 45 / 45 | 0 |
| `t_assert` | UVL.10 | ≤ 500 ns | 0 ns (`tt_-40c_2.85v`) | 45 / 45 | 0 |
| `t_follow` | UVL.11 | ≤ 10000 ns | 0 ns (`tt_-40c_2.85v`) | 45 / 45 | 0 |
| `v_lo` | UVL.7 | ≤ 0.05 V | 9.0314e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |

## `pwr_both_ms_lo3` — Startup and shutdown at 1 V/ms, both rails together, IN = 0.3 VDDL(t), 1.0 nF load.

[Record](pwr_both_ms_lo3/records/20270102-114328-5f99ce5.md) · [Measurements](pwr_both_ms_lo3/corners/20270102-114328-5f99ce5/points.json)

[Terminal stress](pwr_both_ms_lo3/corners/20270102-114328-5f99ce5/stress.csv) passes at 22/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Separately, 3372 peaks exceed the PSP103 warning thresholds and the simulator log holds warnings at 0 points.

| Stress row | Status | Worst signed case | Limit | Points failing |
|---|---|---|---|---|
| SOA.1 | ratified | +3.1500 V VGS on `xonm` (`ss_27c_3.15v`) | 3.30 V | 0 |
| SOA.2 | proposed | +3.1500 V VGS on `xonm` (`fs_-40c_3.15v`) | 3.30 V | 0 |
| SOA.3 | proposed | +3.1500 V VGD on `xonm` (`ss_27c_3.15v`) | 3.30 V | 0 |
| SOA.4 | proposed | -3.1587 V VDS on `xbbp2` (`sf_-40c_3.15v`) | 3.30 V | 0 |
| SOA.5 | proposed | -3.1688 V VDS on `xbbp2` (`fs_-40c_3.15v`) | 3.30 V | 0 |
| SOA.6 | proposed | -3.1500 V VBD on `xng4n` (`ss_27c_3.15v`) | 3.30 V | 0 |
| SOA.7 | proposed | +0.3374 V VBS on `xng4n` (`sf_-40c_3.15v`) | 0.30 V | 23 |
| SOA.9 | proposed | +0.1618 V VGS on `xiip2` (`ss_-40c_3.15v`) | 1.65 V | 0 |

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `vout_uv` | UVL.8 | ≤ 0.2 V | 0.015495 V (`sf_125c_3.15v`) | 45 / 45 | 0 |
| `t_assert` | UVL.10 | ≤ 500 ns | 0 ns (`tt_-40c_2.85v`) | 45 / 45 | 0 |
| `t_follow` | UVL.11 | ≤ 10000 ns | 0 ns (`tt_-40c_2.85v`) | 45 / 45 | 0 |
| `v_lo` | UVL.7 | ≤ 0.05 V | 9.0314e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |

## `pwr_both_us_hi` — Startup and shutdown at 1 V/us, both rails together, IN = 1 VDDL(t), 1.0 nF load.

[Record](pwr_both_us_hi/records/20270102-114339-5f99ce5.md) · [Measurements](pwr_both_us_hi/corners/20270102-114339-5f99ce5/points.json)

[Terminal stress](pwr_both_us_hi/corners/20270102-114339-5f99ce5/stress.csv) passes at 15/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Separately, 5799 peaks exceed the PSP103 warning thresholds and the simulator log holds warnings at 0 points.

| Stress row | Status | Worst signed case | Limit | Points failing |
|---|---|---|---|---|
| SOA.1 | ratified | +3.1500 V VGS on `xlsn3` (`fs_27c_3.15v`) | 3.30 V | 0 |
| SOA.2 | proposed | +3.1500 V VGS on `xlsn3` (`fs_-40c_3.15v`) | 3.30 V | 0 |
| SOA.3 | proposed | -3.1502 V VGD on `xopm` (`ss_125c_3.15v`) | 3.30 V | 0 |
| SOA.4 | proposed | -3.1599 V VDS on `xbbp4` (`tt_125c_3.15v`) | 3.30 V | 0 |
| SOA.5 | proposed | -3.4114 V VDS on `xbbp4` (`ss_-40c_3.15v`) | 3.30 V | 9 |
| SOA.6 | proposed | -3.1500 V VBD on `xlsn2` (`fs_-40c_3.15v`) | 3.30 V | 0 |
| SOA.7 | proposed | -0.4464 V VBD on `xbbp4` (`ss_-40c_3.15v`) | 0.30 V | 30 |
| SOA.9 | proposed | -0.1451 V VGS on `xiin2` (`sf_-40c_3.15v`) | 1.65 V | 0 |

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `vout_uv` | UVL.8 | ≤ 0.2 V | 0.016552 V (`sf_125c_2.85v`) | 45 / 45 | 0 |
| `t_assert` | UVL.10 | ≤ 500 ns | 164.54 ns (`ss_125c_3.15v`) | 45 / 45 | 0 |
| `t_follow` | UVL.11 | ≤ 10000 ns | 69.45 ns (`ss_-40c_2.85v`) | 45 / 45 | 0 |
| `v_hi_gap` | UVL.7 | ≥ -0.05 V | -1.4409e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |

## `pwr_both_us_hi7` — Startup and shutdown at 1 V/us, both rails together, IN = 0.7 VDDL(t), 1.0 nF load.

[Record](pwr_both_us_hi7/records/20270102-114340-5f99ce5.md) · [Measurements](pwr_both_us_hi7/corners/20270102-114340-5f99ce5/points.json)

[Terminal stress](pwr_both_us_hi7/corners/20270102-114340-5f99ce5/stress.csv) passes at 15/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Separately, 5777 peaks exceed the PSP103 warning thresholds and the simulator log holds warnings at 0 points.

| Stress row | Status | Worst signed case | Limit | Points failing |
|---|---|---|---|---|
| SOA.1 | ratified | +3.1500 V VGS on `xlsn3` (`ss_27c_3.15v`) | 3.30 V | 0 |
| SOA.2 | proposed | +3.1500 V VGS on `xlsn3` (`fs_-40c_3.15v`) | 3.30 V | 0 |
| SOA.3 | proposed | -3.1502 V VGD on `xopm` (`ss_125c_3.15v`) | 3.30 V | 0 |
| SOA.4 | proposed | -3.1600 V VDS on `xbbp4` (`sf_125c_3.15v`) | 3.30 V | 0 |
| SOA.5 | proposed | -3.4114 V VDS on `xbbp4` (`ss_-40c_3.15v`) | 3.30 V | 9 |
| SOA.6 | proposed | -3.1500 V VBD on `xlsn2` (`fs_-40c_3.15v`) | 3.30 V | 0 |
| SOA.7 | proposed | -0.4464 V VBD on `xbbp4` (`ss_-40c_3.15v`) | 0.30 V | 30 |
| SOA.9 | proposed | -0.1817 V VGS on `xiin2` (`ss_-40c_3.15v`) | 1.65 V | 0 |

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `vout_uv` | UVL.8 | ≤ 0.2 V | 0.016239 V (`sf_125c_2.85v`) | 45 / 45 | 0 |
| `t_assert` | UVL.10 | ≤ 500 ns | 164.33 ns (`ss_125c_3.15v`) | 45 / 45 | 0 |
| `t_follow` | UVL.11 | ≤ 10000 ns | 69.116 ns (`ss_-40c_2.85v`) | 45 / 45 | 0 |
| `v_hi_gap` | UVL.7 | ≥ -0.05 V | -1.4409e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |

## `pwr_both_us_lo` — Startup and shutdown at 1 V/us, both rails together, IN = 0 VDDL(t), 1.0 nF load.

[Record](pwr_both_us_lo/records/20270102-114341-5f99ce5.md) · [Measurements](pwr_both_us_lo/corners/20270102-114341-5f99ce5/points.json)

[Terminal stress](pwr_both_us_lo/corners/20270102-114341-5f99ce5/stress.csv) passes at 15/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Separately, 4561 peaks exceed the PSP103 warning thresholds and the simulator log holds warnings at 0 points.

| Stress row | Status | Worst signed case | Limit | Points failing |
|---|---|---|---|---|
| SOA.1 | ratified | +3.1500 V VGS on `xbbn2` (`ss_27c_3.15v`) | 3.30 V | 0 |
| SOA.2 | proposed | +3.1500 V VGS on `xbbn2` (`ss_125c_3.15v`) | 3.30 V | 0 |
| SOA.3 | proposed | +3.1500 V VGD on `xbbp2` (`ss_125c_3.15v`) | 3.30 V | 0 |
| SOA.4 | proposed | +3.1500 V VDS on `xbbn3` (`ss_125c_3.15v`) | 3.30 V | 0 |
| SOA.5 | proposed | -3.1962 V VDS on `xbbp2` (`fs_-40c_3.15v`) | 3.30 V | 0 |
| SOA.6 | proposed | -3.1500 V VBD on `xbbn3` (`ss_125c_3.15v`) | 3.30 V | 0 |
| SOA.7 | proposed | -0.4465 V VBD on `xbbp4` (`ss_-40c_3.15v`) | 0.30 V | 30 |
| SOA.9 | proposed | +0.2947 V VGS on `xiip2` (`ss_-40c_3.15v`) | 1.65 V | 0 |

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `vout_uv` | UVL.8 | ≤ 0.2 V | 0.0016436 V (`ss_-40c_3.00v`) | 45 / 45 | 0 |
| `t_assert` | UVL.10 | ≤ 500 ns | 0 ns (`tt_-40c_2.85v`) | 45 / 45 | 0 |
| `t_follow` | UVL.11 | ≤ 10000 ns | 0 ns (`tt_-40c_2.85v`) | 45 / 45 | 0 |
| `v_lo` | UVL.7 | ≤ 0.05 V | 9.0314e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |

## `pwr_both_us_lo3` — Startup and shutdown at 1 V/us, both rails together, IN = 0.3 VDDL(t), 1.0 nF load.

[Record](pwr_both_us_lo3/records/20270102-114342-5f99ce5.md) · [Measurements](pwr_both_us_lo3/corners/20270102-114342-5f99ce5/points.json)

[Terminal stress](pwr_both_us_lo3/corners/20270102-114342-5f99ce5/stress.csv) passes at 15/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Separately, 4558 peaks exceed the PSP103 warning thresholds and the simulator log holds warnings at 0 points.

| Stress row | Status | Worst signed case | Limit | Points failing |
|---|---|---|---|---|
| SOA.1 | ratified | +3.1500 V VGS on `xbbn2` (`ss_27c_3.15v`) | 3.30 V | 0 |
| SOA.2 | proposed | +3.1500 V VGS on `xbbn2` (`ss_125c_3.15v`) | 3.30 V | 0 |
| SOA.3 | proposed | +3.1500 V VGD on `xbbp2` (`ss_125c_3.15v`) | 3.30 V | 0 |
| SOA.4 | proposed | +3.1500 V VDS on `xbbn3` (`ss_125c_3.15v`) | 3.30 V | 0 |
| SOA.5 | proposed | -3.1959 V VDS on `xbbp2` (`fs_-40c_3.15v`) | 3.30 V | 0 |
| SOA.6 | proposed | -3.1500 V VBD on `xbbn3` (`ss_125c_3.15v`) | 3.30 V | 0 |
| SOA.7 | proposed | -0.4465 V VBD on `xbbp4` (`ss_-40c_3.15v`) | 0.30 V | 30 |
| SOA.9 | proposed | +0.3218 V VGS on `xiip2` (`ss_-40c_3.15v`) | 1.65 V | 0 |

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `vout_uv` | UVL.8 | ≤ 0.2 V | 0.0016372 V (`ss_-40c_3.15v`) | 45 / 45 | 0 |
| `t_assert` | UVL.10 | ≤ 500 ns | 0 ns (`tt_-40c_2.85v`) | 45 / 45 | 0 |
| `t_follow` | UVL.11 | ≤ 10000 ns | 0 ns (`tt_-40c_2.85v`) | 45 / 45 | 0 |
| `v_lo` | UVL.7 | ≤ 0.05 V | 9.0314e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |

## `pwr_both_us_tog` — Startup and shutdown at 1 V/us, both rails together, IN = 0 <-> 1 VDDL(t) at 1 MHz, 1.0 nF load.

[Record](pwr_both_us_tog/records/20270102-114930-5f99ce5.md) · [Measurements](pwr_both_us_tog/corners/20270102-114930-5f99ce5/points.json)

[Terminal stress](pwr_both_us_tog/corners/20270102-114930-5f99ce5/stress.csv) passes at 14/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Separately, 8221 peaks exceed the PSP103 warning thresholds and the simulator log holds warnings at 0 points.

| Stress row | Status | Worst signed case | Limit | Points failing |
|---|---|---|---|---|
| SOA.1 | ratified | -3.2849 V VGS on `xlsp2` (`ff_27c_3.15v`) | 3.30 V | 0 |
| SOA.2 | proposed | -3.3028 V VGS on `xlsp2` (`ff_125c_3.15v`) | 3.30 V | 1 |
| SOA.3 | proposed | -3.3028 V VGB on `xlsp2` (`ff_125c_3.15v`) | 3.30 V | 1 |
| SOA.4 | proposed | -3.2817 V VDS on `xng4q` (`ff_-40c_3.15v`) | 3.30 V | 0 |
| SOA.5 | proposed | -3.3028 V VDS on `xlsp1` (`ff_125c_3.15v`) | 3.30 V | 1 |
| SOA.6 | proposed | +3.3028 V VBD on `xlsp1` (`ff_125c_3.15v`) | 3.30 V | 1 |
| SOA.7 | proposed | -0.4466 V VBD on `xbbp4` (`ss_-40c_3.15v`) | 0.30 V | 30 |
| SOA.9 | proposed | +0.3115 V VGS on `xiip2` (`ss_-40c_3.00v`) | 1.65 V | 0 |

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `vout_uv` | UVL.8 | ≤ 0.2 V | 0.0016471 V (`ss_-40c_3.15v`) | 45 / 45 | 0 |
| `t_assert` | UVL.10 | ≤ 500 ns | 153.72 ns (`ss_125c_3.00v`) | 45 / 45 | 0 |
| `t_follow` | UVL.11 | ≤ 10000 ns | 1350.5 ns (`ff_27c_3.15v`) | 45 / 45 | 0 |
| `v_hi_gap` | UVL.7 | ≥ -0.05 V | -1.4286e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `v_lo` | UVL.7 | ≤ 0.05 V | 9.026e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |

## `pwr_both_us_tog37` — Startup and shutdown at 1 V/us, both rails together, IN = 0.3 <-> 0.7 VDDL(t) at 1 MHz, 1.0 nF load.

[Record](pwr_both_us_tog37/records/20270102-114338-5f99ce5.md) · [Measurements](pwr_both_us_tog37/corners/20270102-114338-5f99ce5/points.json)

[Terminal stress](pwr_both_us_tog37/corners/20270102-114338-5f99ce5/stress.csv) passes at 15/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Separately, 8238 peaks exceed the PSP103 warning thresholds and the simulator log holds warnings at 0 points.

| Stress row | Status | Worst signed case | Limit | Points failing |
|---|---|---|---|---|
| SOA.1 | ratified | -3.2736 V VGS on `xlsp1` (`ff_27c_3.15v`) | 3.30 V | 0 |
| SOA.2 | proposed | -3.2896 V VGS on `xlsp1` (`ff_125c_3.15v`) | 3.30 V | 0 |
| SOA.3 | proposed | -3.2896 V VGB on `xlsp1` (`ff_125c_3.15v`) | 3.30 V | 0 |
| SOA.4 | proposed | -3.2821 V VDS on `xng4q` (`ff_-40c_3.15v`) | 3.30 V | 0 |
| SOA.5 | proposed | -3.2896 V VDS on `xlsp2` (`ff_125c_3.15v`) | 3.30 V | 0 |
| SOA.6 | proposed | +3.2896 V VBD on `xlsp2` (`ff_125c_3.15v`) | 3.30 V | 0 |
| SOA.7 | proposed | -0.4465 V VBD on `xbbp4` (`ss_-40c_3.00v`) | 0.30 V | 30 |
| SOA.9 | proposed | +0.3386 V VGS on `xiip2` (`ss_-40c_3.15v`) | 1.65 V | 0 |

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `vout_uv` | UVL.8 | ≤ 0.2 V | 0.0016485 V (`ss_-40c_2.85v`) | 45 / 45 | 0 |
| `t_assert` | UVL.10 | ≤ 500 ns | 154.26 ns (`ss_125c_3.00v`) | 45 / 45 | 0 |
| `t_follow` | UVL.11 | ≤ 10000 ns | 1350.5 ns (`tt_125c_3.15v`) | 45 / 45 | 0 |
| `v_hi_gap` | UVL.7 | ≥ -0.05 V | -1.4255e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `v_lo` | UVL.7 | ≤ 0.05 V | 9.0295e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |

## `pwr_hfirst_ms_hi` — Startup and shutdown at 1 V/ms, VDDH rises and falls first, IN = 1 VDDL(t), 1.0 nF load.

[Record](pwr_hfirst_ms_hi/records/20270102-114248-5f99ce5.md) · [Measurements](pwr_hfirst_ms_hi/corners/20270102-114248-5f99ce5/points.json)

[Terminal stress](pwr_hfirst_ms_hi/corners/20270102-114248-5f99ce5/stress.csv) passes at 39/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Separately, 7930 peaks exceed the PSP103 warning thresholds and the simulator log holds warnings at 45 points.

| Stress row | Status | Worst signed case | Limit | Points failing |
|---|---|---|---|---|
| SOA.1 | ratified | -3.2223 V VGS on `xng4p` (`fs_27c_3.15v`) | 3.30 V | 0 |
| SOA.2 | proposed | -3.2225 V VGS on `xng4p` (`fs_-40c_3.15v`) | 3.30 V | 0 |
| SOA.3 | proposed | -3.2242 V VGD on `xng4n` (`fs_-40c_3.15v`) | 3.30 V | 0 |
| SOA.4 | proposed | -3.1600 V VDS on `xbbp2` (`tt_-40c_3.15v`) | 3.30 V | 0 |
| SOA.5 | proposed | +3.2243 V VDS on `xpg3n` (`ff_-40c_3.15v`) | 3.30 V | 0 |
| SOA.6 | proposed | -3.2355 V VBD on `xpg3n` (`ff_-40c_3.15v`) | 3.30 V | 0 |
| SOA.7 | proposed | -0.3190 V VBD on `xbbp2` (`ss_-40c_2.85v`) | 0.30 V | 6 |
| SOA.9 | proposed | -0.0607 V VGS on `xiin2` (`ss_-40c_2.85v`) | 1.65 V | 0 |

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `vout_uv` | UVL.8 | ≤ 0.2 V | 0.015519 V (`sf_125c_2.85v`) | 45 / 45 | 0 |
| `t_assert` | UVL.10 | ≤ 500 ns | 14.338 ns (`fs_27c_3.15v`) | 45 / 45 | 0 |
| `t_follow` | UVL.11 | ≤ 10000 ns | 0 ns (`tt_-40c_2.85v`) | 45 / 45 | 0 |
| `v_hi_gap` | UVL.7 | ≥ -0.05 V | -1.4409e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |

## `pwr_hfirst_ms_hi7` — Startup and shutdown at 1 V/ms, VDDH rises and falls first, IN = 0.7 VDDL(t), 1.0 nF load.

[Record](pwr_hfirst_ms_hi7/records/20270102-114250-5f99ce5.md) · [Measurements](pwr_hfirst_ms_hi7/corners/20270102-114250-5f99ce5/points.json)

[Terminal stress](pwr_hfirst_ms_hi7/corners/20270102-114250-5f99ce5/stress.csv) passes at 39/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Separately, 7934 peaks exceed the PSP103 warning thresholds and the simulator log holds warnings at 45 points.

| Stress row | Status | Worst signed case | Limit | Points failing |
|---|---|---|---|---|
| SOA.1 | ratified | -3.2222 V VGS on `xng4p` (`fs_27c_3.15v`) | 3.30 V | 0 |
| SOA.2 | proposed | -3.2225 V VGS on `xng4p` (`fs_-40c_3.15v`) | 3.30 V | 0 |
| SOA.3 | proposed | -3.2241 V VGD on `xng4n` (`fs_-40c_3.15v`) | 3.30 V | 0 |
| SOA.4 | proposed | -3.1600 V VDS on `xbbp2` (`tt_-40c_3.15v`) | 3.30 V | 0 |
| SOA.5 | proposed | +3.2243 V VDS on `xpg3n` (`ff_-40c_3.15v`) | 3.30 V | 0 |
| SOA.6 | proposed | -3.2355 V VBD on `xpg3n` (`ff_-40c_3.15v`) | 3.30 V | 0 |
| SOA.7 | proposed | -0.3190 V VBD on `xbbp2` (`ss_-40c_3.00v`) | 0.30 V | 6 |
| SOA.9 | proposed | -0.0772 V VGS on `xiin2` (`ss_-40c_3.00v`) | 1.65 V | 0 |

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `vout_uv` | UVL.8 | ≤ 0.2 V | 0.015519 V (`sf_125c_2.85v`) | 45 / 45 | 0 |
| `t_assert` | UVL.10 | ≤ 500 ns | 14.422 ns (`fs_27c_3.15v`) | 45 / 45 | 0 |
| `t_follow` | UVL.11 | ≤ 10000 ns | 0 ns (`tt_-40c_2.85v`) | 45 / 45 | 0 |
| `v_hi_gap` | UVL.7 | ≥ -0.05 V | -1.4409e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |

## `pwr_hfirst_ms_lo` — Startup and shutdown at 1 V/ms, VDDH rises and falls first, IN = 0 VDDL(t), 1.0 nF load.

[Record](pwr_hfirst_ms_lo/records/20270102-114251-5f99ce5.md) · [Measurements](pwr_hfirst_ms_lo/corners/20270102-114251-5f99ce5/points.json)

[Terminal stress](pwr_hfirst_ms_lo/corners/20270102-114251-5f99ce5/stress.csv) passes at 30/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Separately, 5342 peaks exceed the PSP103 warning thresholds and the simulator log holds warnings at 45 points.

| Stress row | Status | Worst signed case | Limit | Points failing |
|---|---|---|---|---|
| SOA.1 | ratified | -3.1546 V VGS on `xpg3p` (`sf_27c_3.15v`) | 3.30 V | 0 |
| SOA.2 | proposed | -3.1552 V VGS on `xpg3p` (`sf_-40c_3.15v`) | 3.30 V | 0 |
| SOA.3 | proposed | -3.1580 V VGD on `xng4p` (`ss_-40c_3.15v`) | 3.30 V | 0 |
| SOA.4 | proposed | -3.1600 V VDS on `xbbp2` (`tt_-40c_3.15v`) | 3.30 V | 0 |
| SOA.5 | proposed | +3.1667 V VDS on `xng4n` (`sf_-40c_3.15v`) | 3.30 V | 0 |
| SOA.6 | proposed | +3.1552 V VBD on `xpg2p` (`sf_-40c_3.15v`) | 3.30 V | 0 |
| SOA.7 | proposed | +0.3225 V VBS on `xng4n` (`sf_-40c_2.85v`) | 0.30 V | 15 |
| SOA.9 | proposed | +0.1446 V VGS on `xiip2` (`ss_-40c_3.15v`) | 1.65 V | 0 |

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `vout_uv` | UVL.8 | ≤ 0.2 V | 0.015519 V (`sf_125c_2.85v`) | 45 / 45 | 0 |
| `t_assert` | UVL.10 | ≤ 500 ns | 0 ns (`tt_-40c_2.85v`) | 45 / 45 | 0 |
| `t_follow` | UVL.11 | ≤ 10000 ns | 0 ns (`tt_-40c_2.85v`) | 45 / 45 | 0 |
| `v_lo` | UVL.7 | ≤ 0.05 V | 9.0314e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |

## `pwr_hfirst_ms_lo3` — Startup and shutdown at 1 V/ms, VDDH rises and falls first, IN = 0.3 VDDL(t), 1.0 nF load.

[Record](pwr_hfirst_ms_lo3/records/20270102-114252-5f99ce5.md) · [Measurements](pwr_hfirst_ms_lo3/corners/20270102-114252-5f99ce5/points.json)

[Terminal stress](pwr_hfirst_ms_lo3/corners/20270102-114252-5f99ce5/stress.csv) passes at 30/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Separately, 5347 peaks exceed the PSP103 warning thresholds and the simulator log holds warnings at 45 points.

| Stress row | Status | Worst signed case | Limit | Points failing |
|---|---|---|---|---|
| SOA.1 | ratified | -3.1546 V VGS on `xpg3p` (`sf_27c_3.15v`) | 3.30 V | 0 |
| SOA.2 | proposed | -3.1552 V VGS on `xpg3p` (`sf_-40c_3.15v`) | 3.30 V | 0 |
| SOA.3 | proposed | -3.1580 V VGD on `xng4p` (`ss_-40c_3.15v`) | 3.30 V | 0 |
| SOA.4 | proposed | -3.1600 V VDS on `xbbp2` (`tt_-40c_3.15v`) | 3.30 V | 0 |
| SOA.5 | proposed | +3.1667 V VDS on `xng4n` (`sf_-40c_3.15v`) | 3.30 V | 0 |
| SOA.6 | proposed | +3.1552 V VBD on `xpg2p` (`sf_-40c_3.15v`) | 3.30 V | 0 |
| SOA.7 | proposed | +0.3225 V VBS on `xng4n` (`sf_-40c_2.85v`) | 0.30 V | 15 |
| SOA.9 | proposed | +0.1613 V VGS on `xiip2` (`ss_-40c_3.15v`) | 1.65 V | 0 |

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `vout_uv` | UVL.8 | ≤ 0.2 V | 0.015519 V (`sf_125c_2.85v`) | 45 / 45 | 0 |
| `t_assert` | UVL.10 | ≤ 500 ns | 0 ns (`tt_-40c_2.85v`) | 45 / 45 | 0 |
| `t_follow` | UVL.11 | ≤ 10000 ns | 0 ns (`tt_-40c_2.85v`) | 45 / 45 | 0 |
| `v_lo` | UVL.7 | ≤ 0.05 V | 9.0314e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |

## `pwr_hfirst_us_hi` — Startup and shutdown at 1 V/us, VDDH rises and falls first, IN = 1 VDDL(t), 1.0 nF load.

[Record](pwr_hfirst_us_hi/records/20270102-114253-5f99ce5.md) · [Measurements](pwr_hfirst_us_hi/corners/20270102-114253-5f99ce5/points.json)

[Terminal stress](pwr_hfirst_us_hi/corners/20270102-114253-5f99ce5/stress.csv) passes at 12/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Separately, 8482 peaks exceed the PSP103 warning thresholds and the simulator log holds warnings at 0 points.

| Stress row | Status | Worst signed case | Limit | Points failing |
|---|---|---|---|---|
| SOA.1 | ratified | -3.2223 V VGS on `xng4p` (`fs_27c_3.15v`) | 3.30 V | 0 |
| SOA.2 | proposed | -3.2225 V VGS on `xng4p` (`fs_-40c_3.15v`) | 3.30 V | 0 |
| SOA.3 | proposed | -3.2243 V VGD on `xng4n` (`fs_-40c_3.15v`) | 3.30 V | 0 |
| SOA.4 | proposed | +3.1856 V VDS on `xuvkn` (`sf_125c_3.15v`) | 3.30 V | 0 |
| SOA.5 | proposed | +3.3125 V VDS on `xpg3n` (`sf_-40c_3.15v`) | 3.30 V | 4 |
| SOA.6 | proposed | -3.2339 V VBD on `xpg3n` (`ff_-40c_3.15v`) | 3.30 V | 0 |
| SOA.7 | proposed | -0.4603 V VBD on `xbbp2` (`ss_-40c_3.15v`) | 0.30 V | 33 |
| SOA.9 | proposed | -0.1106 V VGS on `xiin2` (`sf_-40c_2.85v`) | 1.65 V | 0 |

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `vout_uv` | UVL.8 | ≤ 0.2 V | 0.0016113 V (`ss_-40c_3.00v`) | 45 / 45 | 0 |
| `t_assert` | UVL.10 | ≤ 500 ns | 435.93 ns (`fs_125c_3.00v`) | 45 / 45 | 0 |
| `t_follow` | UVL.11 | ≤ 10000 ns | 0 ns (`tt_-40c_2.85v`) | 45 / 45 | 0 |
| `v_hi_gap` | UVL.7 | ≥ -0.05 V | -1.4409e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |

## `pwr_hfirst_us_hi7` — Startup and shutdown at 1 V/us, VDDH rises and falls first, IN = 0.7 VDDL(t), 1.0 nF load.

[Record](pwr_hfirst_us_hi7/records/20270102-114254-5f99ce5.md) · [Measurements](pwr_hfirst_us_hi7/corners/20270102-114254-5f99ce5/points.json)

[Terminal stress](pwr_hfirst_us_hi7/corners/20270102-114254-5f99ce5/stress.csv) passes at 12/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Separately, 8471 peaks exceed the PSP103 warning thresholds and the simulator log holds warnings at 0 points.

| Stress row | Status | Worst signed case | Limit | Points failing |
|---|---|---|---|---|
| SOA.1 | ratified | -3.2223 V VGS on `xng4p` (`fs_27c_3.15v`) | 3.30 V | 0 |
| SOA.2 | proposed | -3.2224 V VGS on `xng4p` (`fs_-40c_3.15v`) | 3.30 V | 0 |
| SOA.3 | proposed | -3.2242 V VGD on `xng4n` (`fs_27c_3.15v`) | 3.30 V | 0 |
| SOA.4 | proposed | +3.1855 V VDS on `xuvkn` (`sf_125c_3.15v`) | 3.30 V | 0 |
| SOA.5 | proposed | +3.3125 V VDS on `xpg3n` (`sf_-40c_3.15v`) | 3.30 V | 4 |
| SOA.6 | proposed | -3.2339 V VBD on `xpg3n` (`ff_-40c_3.15v`) | 3.30 V | 0 |
| SOA.7 | proposed | -0.4603 V VBD on `xbbp2` (`ss_-40c_3.15v`) | 0.30 V | 33 |
| SOA.9 | proposed | -0.1496 V VGS on `xiin2` (`ss_-40c_2.85v`) | 1.65 V | 0 |

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `vout_uv` | UVL.8 | ≤ 0.2 V | 0.0016113 V (`ss_-40c_3.00v`) | 45 / 45 | 0 |
| `t_assert` | UVL.10 | ≤ 500 ns | 436.08 ns (`fs_125c_2.85v`) | 45 / 45 | 0 |
| `t_follow` | UVL.11 | ≤ 10000 ns | 0 ns (`tt_-40c_2.85v`) | 45 / 45 | 0 |
| `v_hi_gap` | UVL.7 | ≥ -0.05 V | -1.4409e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |

## `pwr_hfirst_us_lo` — Startup and shutdown at 1 V/us, VDDH rises and falls first, IN = 0 VDDL(t), 1.0 nF load.

[Record](pwr_hfirst_us_lo/records/20270102-114254-5f99ce5.md) · [Measurements](pwr_hfirst_us_lo/corners/20270102-114254-5f99ce5/points.json)

[Terminal stress](pwr_hfirst_us_lo/corners/20270102-114254-5f99ce5/stress.csv) passes at 12/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Separately, 5607 peaks exceed the PSP103 warning thresholds and the simulator log holds warnings at 0 points.

| Stress row | Status | Worst signed case | Limit | Points failing |
|---|---|---|---|---|
| SOA.1 | ratified | -3.1581 V VGS on `xng4p` (`ss_27c_3.15v`) | 3.30 V | 0 |
| SOA.2 | proposed | -3.1577 V VGS on `xng4p` (`ss_-40c_3.15v`) | 3.30 V | 0 |
| SOA.3 | proposed | -3.1668 V VGD on `xng4p` (`ss_27c_3.15v`) | 3.30 V | 0 |
| SOA.4 | proposed | +3.1600 V VDS on `xpg3n` (`ss_125c_3.15v`) | 3.30 V | 0 |
| SOA.5 | proposed | +3.3125 V VDS on `xpg3n` (`sf_-40c_3.15v`) | 3.30 V | 4 |
| SOA.6 | proposed | -3.1587 V VBD on `xpg3n` (`ss_-40c_3.15v`) | 3.30 V | 0 |
| SOA.7 | proposed | -0.4634 V VBD on `xbbp4` (`ss_-40c_3.15v`) | 0.30 V | 33 |
| SOA.9 | proposed | +0.2948 V VGS on `xiip2` (`ss_-40c_3.15v`) | 1.65 V | 0 |

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `vout_uv` | UVL.8 | ≤ 0.2 V | 0.0016113 V (`ss_-40c_3.00v`) | 45 / 45 | 0 |
| `t_assert` | UVL.10 | ≤ 500 ns | 0 ns (`tt_-40c_2.85v`) | 45 / 45 | 0 |
| `t_follow` | UVL.11 | ≤ 10000 ns | 0 ns (`tt_-40c_2.85v`) | 45 / 45 | 0 |
| `v_lo` | UVL.7 | ≤ 0.05 V | 9.0314e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |

## `pwr_hfirst_us_lo3` — Startup and shutdown at 1 V/us, VDDH rises and falls first, IN = 0.3 VDDL(t), 1.0 nF load.

[Record](pwr_hfirst_us_lo3/records/20270102-114255-5f99ce5.md) · [Measurements](pwr_hfirst_us_lo3/corners/20270102-114255-5f99ce5/points.json)

[Terminal stress](pwr_hfirst_us_lo3/corners/20270102-114255-5f99ce5/stress.csv) passes at 12/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Separately, 5611 peaks exceed the PSP103 warning thresholds and the simulator log holds warnings at 0 points.

| Stress row | Status | Worst signed case | Limit | Points failing |
|---|---|---|---|---|
| SOA.1 | ratified | -3.1581 V VGS on `xng4p` (`fs_27c_3.15v`) | 3.30 V | 0 |
| SOA.2 | proposed | -3.1577 V VGS on `xng4p` (`fs_-40c_3.15v`) | 3.30 V | 0 |
| SOA.3 | proposed | -3.1668 V VGD on `xng4p` (`ss_27c_3.15v`) | 3.30 V | 0 |
| SOA.4 | proposed | +3.1600 V VDS on `xpg3n` (`ss_125c_3.15v`) | 3.30 V | 0 |
| SOA.5 | proposed | +3.3125 V VDS on `xpg3n` (`sf_-40c_3.15v`) | 3.30 V | 4 |
| SOA.6 | proposed | -3.1587 V VBD on `xpg3n` (`ss_-40c_3.15v`) | 3.30 V | 0 |
| SOA.7 | proposed | -0.4634 V VBD on `xbbp4` (`ss_-40c_3.15v`) | 0.30 V | 33 |
| SOA.9 | proposed | +0.3214 V VGS on `xiip2` (`ss_-40c_3.00v`) | 1.65 V | 0 |

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `vout_uv` | UVL.8 | ≤ 0.2 V | 0.0016113 V (`ss_-40c_3.00v`) | 45 / 45 | 0 |
| `t_assert` | UVL.10 | ≤ 500 ns | 0 ns (`tt_-40c_2.85v`) | 45 / 45 | 0 |
| `t_follow` | UVL.11 | ≤ 10000 ns | 0 ns (`tt_-40c_2.85v`) | 45 / 45 | 0 |
| `v_lo` | UVL.7 | ≤ 0.05 V | 9.0314e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |

## `pwr_hfirst_us_tog` — Startup and shutdown at 1 V/us, VDDH rises and falls first, IN = 0 <-> 1 VDDL(t) at 1 MHz, 1.0 nF load.

[Record](pwr_hfirst_us_tog/records/20270102-114541-5f99ce5.md) · [Measurements](pwr_hfirst_us_tog/corners/20270102-114541-5f99ce5/points.json)

[Terminal stress](pwr_hfirst_us_tog/corners/20270102-114541-5f99ce5/stress.csv) passes at 12/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Separately, 9069 peaks exceed the PSP103 warning thresholds and the simulator log holds warnings at 0 points.

| Stress row | Status | Worst signed case | Limit | Points failing |
|---|---|---|---|---|
| SOA.1 | ratified | -3.2849 V VGS on `xlsp2` (`ff_27c_3.15v`) | 3.30 V | 0 |
| SOA.2 | proposed | -3.3028 V VGS on `xlsp2` (`ff_125c_3.15v`) | 3.30 V | 1 |
| SOA.3 | proposed | -3.3028 V VGB on `xlsp2` (`ff_125c_3.15v`) | 3.30 V | 1 |
| SOA.4 | proposed | -3.2817 V VDS on `xng4q` (`ff_-40c_3.15v`) | 3.30 V | 0 |
| SOA.5 | proposed | +3.3122 V VDS on `xpg3n` (`sf_-40c_3.15v`) | 3.30 V | 5 |
| SOA.6 | proposed | +3.3028 V VBD on `xlsp1` (`ff_125c_3.15v`) | 3.30 V | 1 |
| SOA.7 | proposed | -0.4627 V VBD on `xbbp4` (`ss_-40c_2.85v`) | 0.30 V | 32 |
| SOA.9 | proposed | +0.3340 V VGS on `xiip2` (`ss_-40c_3.00v`) | 1.65 V | 0 |

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `vout_uv` | UVL.8 | ≤ 0.2 V | 0.0016111 V (`ss_-40c_3.00v`) | 45 / 45 | 0 |
| `t_assert` | UVL.10 | ≤ 500 ns | 408.67 ns (`fs_27c_3.00v`) | 45 / 45 | 0 |
| `t_follow` | UVL.11 | ≤ 10000 ns | 1300.5 ns (`tt_-40c_3.00v`) | 45 / 45 | 0 |
| `v_hi_gap` | UVL.7 | ≥ -0.05 V | -1.4286e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `v_lo` | UVL.7 | ≤ 0.05 V | 9.0281e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |

## `pwr_hfirst_us_tog37` — Startup and shutdown at 1 V/us, VDDH rises and falls first, IN = 0.3 <-> 0.7 VDDL(t) at 1 MHz, 1.0 nF load.

[Record](pwr_hfirst_us_tog37/records/20270102-114533-5f99ce5.md) · [Measurements](pwr_hfirst_us_tog37/corners/20270102-114533-5f99ce5/points.json)

[Terminal stress](pwr_hfirst_us_tog37/corners/20270102-114533-5f99ce5/stress.csv) passes at 13/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Separately, 9052 peaks exceed the PSP103 warning thresholds and the simulator log holds warnings at 0 points.

| Stress row | Status | Worst signed case | Limit | Points failing |
|---|---|---|---|---|
| SOA.1 | ratified | -3.2736 V VGS on `xlsp1` (`ff_27c_3.15v`) | 3.30 V | 0 |
| SOA.2 | proposed | -3.2896 V VGS on `xlsp1` (`ff_125c_3.15v`) | 3.30 V | 0 |
| SOA.3 | proposed | -3.2896 V VGB on `xlsp1` (`ff_125c_3.15v`) | 3.30 V | 0 |
| SOA.4 | proposed | -3.2821 V VDS on `xng4q` (`ff_-40c_3.15v`) | 3.30 V | 0 |
| SOA.5 | proposed | +3.3122 V VDS on `xpg3n` (`sf_-40c_3.15v`) | 3.30 V | 4 |
| SOA.6 | proposed | +3.2896 V VBD on `xlsp2` (`ff_125c_3.15v`) | 3.30 V | 0 |
| SOA.7 | proposed | -0.4627 V VBD on `xbbp4` (`ss_-40c_2.85v`) | 0.30 V | 32 |
| SOA.9 | proposed | +0.3380 V VGS on `xiip2` (`ss_-40c_3.00v`) | 1.65 V | 0 |

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `vout_uv` | UVL.8 | ≤ 0.2 V | 0.0016111 V (`ss_-40c_3.00v`) | 45 / 45 | 0 |
| `t_assert` | UVL.10 | ≤ 500 ns | 407.71 ns (`fs_27c_3.00v`) | 45 / 45 | 0 |
| `t_follow` | UVL.11 | ≤ 10000 ns | 1300.5 ns (`ff_125c_3.00v`) | 45 / 45 | 0 |
| `v_hi_gap` | UVL.7 | ≥ -0.05 V | -1.4256e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `v_lo` | UVL.7 | ≤ 0.05 V | 9.0295e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |

## `pwr_lfirst_ms_hi` — Startup and shutdown at 1 V/ms, VDDL rises and falls first, IN = 1 VDDL(t), 1.0 nF load.

[Record](pwr_lfirst_ms_hi/records/20270102-114322-5f99ce5.md) · [Measurements](pwr_lfirst_ms_hi/corners/20270102-114322-5f99ce5/points.json)

[Terminal stress](pwr_lfirst_ms_hi/corners/20270102-114322-5f99ce5/stress.csv) passes at 39/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Separately, 7945 peaks exceed the PSP103 warning thresholds and the simulator log holds warnings at 45 points.

| Stress row | Status | Worst signed case | Limit | Points failing |
|---|---|---|---|---|
| SOA.1 | ratified | +3.1770 V VGS on `xpg3n` (`ss_27c_3.15v`) | 3.30 V | 0 |
| SOA.2 | proposed | +3.1843 V VGS on `xpg3n` (`tt_-40c_3.15v`) | 3.30 V | 0 |
| SOA.3 | proposed | +3.2730 V VGB on `xpg3n` (`ss_-40c_3.15v`) | 3.30 V | 0 |
| SOA.4 | proposed | +3.2354 V VDS on `xpg2n` (`ss_125c_3.15v`) | 3.30 V | 0 |
| SOA.5 | proposed | -3.3198 V VDS on `xbbp4` (`ss_-40c_3.15v`) | 3.30 V | 1 |
| SOA.6 | proposed | -3.2730 V VBD on `xpg2n` (`ss_-40c_3.15v`) | 3.30 V | 0 |
| SOA.7 | proposed | -0.3106 V VBD on `xbbp4` (`ss_-40c_2.85v`) | 0.30 V | 6 |
| SOA.9 | proposed | -0.0891 V VGS on `xiin2` (`ss_-40c_2.85v`) | 1.65 V | 0 |

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `vout_uv` | UVL.8 | ≤ 0.2 V | 0.015696 V (`sf_125c_3.15v`) | 45 / 45 | 0 |
| `t_assert` | UVL.10 | ≤ 500 ns | 54.655 ns (`fs_-40c_2.85v`) | 45 / 45 | 0 |
| `t_follow` | UVL.11 | ≤ 10000 ns | 0 ns (`tt_-40c_2.85v`) | 45 / 45 | 0 |
| `v_hi_gap` | UVL.7 | ≥ -0.05 V | -1.4409e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |

## `pwr_lfirst_ms_hi7` — Startup and shutdown at 1 V/ms, VDDL rises and falls first, IN = 0.7 VDDL(t), 1.0 nF load.

[Record](pwr_lfirst_ms_hi7/records/20270102-114323-5f99ce5.md) · [Measurements](pwr_lfirst_ms_hi7/corners/20270102-114323-5f99ce5/points.json)

[Terminal stress](pwr_lfirst_ms_hi7/corners/20270102-114323-5f99ce5/stress.csv) passes at 39/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Separately, 7962 peaks exceed the PSP103 warning thresholds and the simulator log holds warnings at 45 points.

| Stress row | Status | Worst signed case | Limit | Points failing |
|---|---|---|---|---|
| SOA.1 | ratified | +3.1769 V VGS on `xpg3n` (`ss_27c_3.15v`) | 3.30 V | 0 |
| SOA.2 | proposed | +3.1843 V VGS on `xpg3n` (`tt_-40c_3.15v`) | 3.30 V | 0 |
| SOA.3 | proposed | +3.2731 V VGB on `xpg3n` (`ss_-40c_3.15v`) | 3.30 V | 0 |
| SOA.4 | proposed | +3.2354 V VDS on `xpg2n` (`ss_125c_3.15v`) | 3.30 V | 0 |
| SOA.5 | proposed | -3.3198 V VDS on `xbbp4` (`ss_-40c_3.15v`) | 3.30 V | 1 |
| SOA.6 | proposed | -3.2731 V VBD on `xpg2n` (`ss_-40c_3.15v`) | 3.30 V | 0 |
| SOA.7 | proposed | -0.3106 V VBD on `xbbp4` (`ss_-40c_2.85v`) | 0.30 V | 6 |
| SOA.9 | proposed | -0.1160 V VGS on `xiin2` (`ss_-40c_3.15v`) | 1.65 V | 0 |

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `vout_uv` | UVL.8 | ≤ 0.2 V | 0.015692 V (`sf_125c_2.85v`) | 45 / 45 | 0 |
| `t_assert` | UVL.10 | ≤ 500 ns | 54.656 ns (`fs_-40c_2.85v`) | 45 / 45 | 0 |
| `t_follow` | UVL.11 | ≤ 10000 ns | 0 ns (`tt_-40c_2.85v`) | 45 / 45 | 0 |
| `v_hi_gap` | UVL.7 | ≥ -0.05 V | -1.4409e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |

## `pwr_lfirst_ms_lo` — Startup and shutdown at 1 V/ms, VDDL rises and falls first, IN = 0 VDDL(t), 1.0 nF load.

[Record](pwr_lfirst_ms_lo/records/20270102-114324-5f99ce5.md) · [Measurements](pwr_lfirst_ms_lo/corners/20270102-114324-5f99ce5/points.json)

[Terminal stress](pwr_lfirst_ms_lo/corners/20270102-114324-5f99ce5/stress.csv) passes at 10/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Separately, 5101 peaks exceed the PSP103 warning thresholds and the simulator log holds warnings at 45 points.

| Stress row | Status | Worst signed case | Limit | Points failing |
|---|---|---|---|---|
| SOA.1 | ratified | +3.1660 V VGS on `xpg3m` (`ss_27c_3.15v`) | 3.30 V | 0 |
| SOA.2 | proposed | +3.1669 V VGS on `xpg3m` (`ss_-40c_3.15v`) | 3.30 V | 0 |
| SOA.3 | proposed | +3.2067 V VGB on `xundn` (`ss_-40c_3.15v`) | 3.30 V | 0 |
| SOA.4 | proposed | -3.1600 V VDS on `xbbp2` (`sf_-40c_3.15v`) | 3.30 V | 0 |
| SOA.5 | proposed | +3.5063 V VDS on `xng4n` (`sf_-40c_3.15v`) | 3.30 V | 25 |
| SOA.6 | proposed | -3.2067 V VBD on `xuh1n` (`ss_-40c_3.15v`) | 3.30 V | 0 |
| SOA.7 | proposed | +0.3571 V VBS on `xng4n` (`sf_-40c_3.15v`) | 0.30 V | 30 |
| SOA.9 | proposed | +0.1455 V VGS on `xiip2` (`ss_-40c_2.85v`) | 1.65 V | 0 |

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `vout_uv` | UVL.8 | ≤ 0.2 V | 0.015427 V (`sf_125c_2.85v`) | 45 / 45 | 0 |
| `t_assert` | UVL.10 | ≤ 500 ns | 0 ns (`tt_-40c_2.85v`) | 45 / 45 | 0 |
| `t_follow` | UVL.11 | ≤ 10000 ns | 0 ns (`tt_-40c_2.85v`) | 45 / 45 | 0 |
| `v_lo` | UVL.7 | ≤ 0.05 V | 9.0314e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |

## `pwr_lfirst_ms_lo3` — Startup and shutdown at 1 V/ms, VDDL rises and falls first, IN = 0.3 VDDL(t), 1.0 nF load.

[Record](pwr_lfirst_ms_lo3/records/20270102-114325-5f99ce5.md) · [Measurements](pwr_lfirst_ms_lo3/corners/20270102-114325-5f99ce5/points.json)

[Terminal stress](pwr_lfirst_ms_lo3/corners/20270102-114325-5f99ce5/stress.csv) passes at 10/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Separately, 5101 peaks exceed the PSP103 warning thresholds and the simulator log holds warnings at 45 points.

| Stress row | Status | Worst signed case | Limit | Points failing |
|---|---|---|---|---|
| SOA.1 | ratified | +3.1660 V VGS on `xpg3m` (`ss_27c_3.15v`) | 3.30 V | 0 |
| SOA.2 | proposed | +3.1669 V VGS on `xpg3m` (`ss_-40c_3.15v`) | 3.30 V | 0 |
| SOA.3 | proposed | +3.2067 V VGB on `xundn` (`ss_-40c_3.15v`) | 3.30 V | 0 |
| SOA.4 | proposed | -3.1600 V VDS on `xbbp2` (`ff_-40c_3.15v`) | 3.30 V | 0 |
| SOA.5 | proposed | +3.5062 V VDS on `xng4n` (`sf_-40c_3.15v`) | 3.30 V | 25 |
| SOA.6 | proposed | -3.2067 V VBD on `xuh1n` (`ss_-40c_3.15v`) | 3.30 V | 0 |
| SOA.7 | proposed | +0.3571 V VBS on `xng4n` (`sf_-40c_3.15v`) | 0.30 V | 30 |
| SOA.9 | proposed | +0.1622 V VGS on `xiip2` (`ss_-40c_2.85v`) | 1.65 V | 0 |

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `vout_uv` | UVL.8 | ≤ 0.2 V | 0.015427 V (`sf_125c_2.85v`) | 45 / 45 | 0 |
| `t_assert` | UVL.10 | ≤ 500 ns | 0 ns (`tt_-40c_2.85v`) | 45 / 45 | 0 |
| `t_follow` | UVL.11 | ≤ 10000 ns | 0 ns (`tt_-40c_2.85v`) | 45 / 45 | 0 |
| `v_lo` | UVL.7 | ≤ 0.05 V | 9.0314e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |

## `pwr_lfirst_us_hi` — Startup and shutdown at 1 V/us, VDDL rises and falls first, IN = 1 VDDL(t), 1.0 nF load.

[Record](pwr_lfirst_us_hi/records/20270102-114635-5f99ce5.md) · [Measurements](pwr_lfirst_us_hi/corners/20270102-114635-5f99ce5/points.json)

[Terminal stress](pwr_lfirst_us_hi/corners/20270102-114635-5f99ce5/stress.csv) passes at 15/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Separately, 8292 peaks exceed the PSP103 warning thresholds and the simulator log holds warnings at 0 points.

| Stress row | Status | Worst signed case | Limit | Points failing |
|---|---|---|---|---|
| SOA.1 | ratified | +3.1771 V VGS on `xpg3n` (`ss_27c_3.15v`) | 3.30 V | 0 |
| SOA.2 | proposed | +3.1848 V VGS on `xpg3n` (`tt_-40c_3.15v`) | 3.30 V | 0 |
| SOA.3 | proposed | +3.2805 V VGB on `xpg3n` (`ss_-40c_3.15v`) | 3.30 V | 0 |
| SOA.4 | proposed | +3.2357 V VDS on `xpg2n` (`ss_27c_3.15v`) | 3.30 V | 0 |
| SOA.5 | proposed | -3.4114 V VDS on `xbbp4` (`ss_-40c_3.15v`) | 3.30 V | 9 |
| SOA.6 | proposed | -3.2805 V VBD on `xpg2n` (`ss_-40c_3.15v`) | 3.30 V | 0 |
| SOA.7 | proposed | -0.4465 V VBD on `xbbp4` (`ss_-40c_3.15v`) | 0.30 V | 30 |
| SOA.9 | proposed | -0.1789 V VGS on `xiin2` (`ss_-40c_3.15v`) | 1.65 V | 0 |

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `vout_uv` | UVL.8 | ≤ 0.2 V | 0.026211 V (`sf_125c_2.85v`) | 45 / 45 | 0 |
| `t_assert` | UVL.10 | ≤ 500 ns | 97.283 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `t_follow` | UVL.11 | ≤ 10000 ns | 69.443 ns (`ss_-40c_2.85v`) | 45 / 45 | 0 |
| `v_hi_gap` | UVL.7 | ≥ -0.05 V | -1.4409e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |

## `pwr_lfirst_us_hi7` — Startup and shutdown at 1 V/us, VDDL rises and falls first, IN = 0.7 VDDL(t), 1.0 nF load.

[Record](pwr_lfirst_us_hi7/records/20270102-114636-5f99ce5.md) · [Measurements](pwr_lfirst_us_hi7/corners/20270102-114636-5f99ce5/points.json)

[Terminal stress](pwr_lfirst_us_hi7/corners/20270102-114636-5f99ce5/stress.csv) passes at 15/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Separately, 8307 peaks exceed the PSP103 warning thresholds and the simulator log holds warnings at 0 points.

| Stress row | Status | Worst signed case | Limit | Points failing |
|---|---|---|---|---|
| SOA.1 | ratified | +3.1772 V VGS on `xpg3n` (`ss_27c_3.15v`) | 3.30 V | 0 |
| SOA.2 | proposed | +3.1848 V VGS on `xpg3n` (`tt_-40c_3.15v`) | 3.30 V | 0 |
| SOA.3 | proposed | +3.2806 V VGB on `xpg3n` (`ss_-40c_3.15v`) | 3.30 V | 0 |
| SOA.4 | proposed | +3.2357 V VDS on `xpg2n` (`ss_-40c_3.15v`) | 3.30 V | 0 |
| SOA.5 | proposed | -3.4114 V VDS on `xbbp4` (`ss_-40c_3.15v`) | 3.30 V | 9 |
| SOA.6 | proposed | -3.2806 V VBD on `xpg2n` (`ss_-40c_3.15v`) | 3.30 V | 0 |
| SOA.7 | proposed | -0.4465 V VBD on `xbbp4` (`ss_-40c_3.15v`) | 0.30 V | 30 |
| SOA.9 | proposed | -0.2137 V VGS on `xiin2` (`ss_-40c_3.15v`) | 1.65 V | 0 |

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `vout_uv` | UVL.8 | ≤ 0.2 V | 0.026168 V (`sf_125c_2.85v`) | 45 / 45 | 0 |
| `t_assert` | UVL.10 | ≤ 500 ns | 97.3 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `t_follow` | UVL.11 | ≤ 10000 ns | 69.101 ns (`ss_-40c_2.85v`) | 45 / 45 | 0 |
| `v_hi_gap` | UVL.7 | ≥ -0.05 V | -1.4409e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |

## `pwr_lfirst_us_lo` — Startup and shutdown at 1 V/us, VDDL rises and falls first, IN = 0 VDDL(t), 1.0 nF load.

[Record](pwr_lfirst_us_lo/records/20270102-114637-5f99ce5.md) · [Measurements](pwr_lfirst_us_lo/corners/20270102-114637-5f99ce5/points.json)

[Terminal stress](pwr_lfirst_us_lo/corners/20270102-114637-5f99ce5/stress.csv) passes at 10/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Separately, 5389 peaks exceed the PSP103 warning thresholds and the simulator log holds warnings at 0 points.

| Stress row | Status | Worst signed case | Limit | Points failing |
|---|---|---|---|---|
| SOA.1 | ratified | +3.1673 V VGS on `xpg3m` (`ss_27c_3.15v`) | 3.30 V | 0 |
| SOA.2 | proposed | +3.1683 V VGS on `xpg3m` (`ss_-40c_3.15v`) | 3.30 V | 0 |
| SOA.3 | proposed | +3.2124 V VGB on `xundn` (`ss_-40c_3.15v`) | 3.30 V | 0 |
| SOA.4 | proposed | +3.1600 V VDS on `xpg3n` (`ss_125c_3.15v`) | 3.30 V | 0 |
| SOA.5 | proposed | +3.5049 V VDS on `xng4n` (`sf_-40c_3.15v`) | 3.30 V | 25 |
| SOA.6 | proposed | -3.2124 V VBD on `xuh1n` (`ss_-40c_3.15v`) | 3.30 V | 0 |
| SOA.7 | proposed | -0.4466 V VBD on `xbbp4` (`ss_-40c_2.85v`) | 0.30 V | 30 |
| SOA.9 | proposed | +0.2960 V VGS on `xiip2` (`ss_-40c_2.85v`) | 1.65 V | 0 |

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `vout_uv` | UVL.8 | ≤ 0.2 V | 0.0016394 V (`ss_-40c_3.00v`) | 45 / 45 | 0 |
| `t_assert` | UVL.10 | ≤ 500 ns | 0 ns (`tt_-40c_2.85v`) | 45 / 45 | 0 |
| `t_follow` | UVL.11 | ≤ 10000 ns | 0 ns (`tt_-40c_2.85v`) | 45 / 45 | 0 |
| `v_lo` | UVL.7 | ≤ 0.05 V | 9.0314e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |

## `pwr_lfirst_us_lo3` — Startup and shutdown at 1 V/us, VDDL rises and falls first, IN = 0.3 VDDL(t), 1.0 nF load.

[Record](pwr_lfirst_us_lo3/records/20270102-114638-5f99ce5.md) · [Measurements](pwr_lfirst_us_lo3/corners/20270102-114638-5f99ce5/points.json)

[Terminal stress](pwr_lfirst_us_lo3/corners/20270102-114638-5f99ce5/stress.csv) passes at 10/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Separately, 5380 peaks exceed the PSP103 warning thresholds and the simulator log holds warnings at 0 points.

| Stress row | Status | Worst signed case | Limit | Points failing |
|---|---|---|---|---|
| SOA.1 | ratified | +3.1673 V VGS on `xpg3m` (`ss_27c_3.15v`) | 3.30 V | 0 |
| SOA.2 | proposed | +3.1683 V VGS on `xpg3m` (`ss_-40c_3.15v`) | 3.30 V | 0 |
| SOA.3 | proposed | +3.2124 V VGB on `xundn` (`ss_-40c_3.15v`) | 3.30 V | 0 |
| SOA.4 | proposed | +3.1600 V VDS on `xng4n` (`ss_125c_3.15v`) | 3.30 V | 0 |
| SOA.5 | proposed | +3.5049 V VDS on `xng4n` (`sf_-40c_3.15v`) | 3.30 V | 25 |
| SOA.6 | proposed | -3.2124 V VBD on `xuh1n` (`ss_-40c_3.15v`) | 3.30 V | 0 |
| SOA.7 | proposed | -0.4466 V VBD on `xbbp4` (`ss_-40c_2.85v`) | 0.30 V | 30 |
| SOA.9 | proposed | +0.3224 V VGS on `xiip2` (`ss_-40c_2.85v`) | 1.65 V | 0 |

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `vout_uv` | UVL.8 | ≤ 0.2 V | 0.0016395 V (`ss_-40c_3.15v`) | 45 / 45 | 0 |
| `t_assert` | UVL.10 | ≤ 500 ns | 0 ns (`tt_-40c_2.85v`) | 45 / 45 | 0 |
| `t_follow` | UVL.11 | ≤ 10000 ns | 0 ns (`tt_-40c_2.85v`) | 45 / 45 | 0 |
| `v_lo` | UVL.7 | ≤ 0.05 V | 9.0314e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |

## `pwr_lfirst_us_tog` — Startup and shutdown at 1 V/us, VDDL rises and falls first, IN = 0 <-> 1 VDDL(t) at 1 MHz, 1.0 nF load.

[Record](pwr_lfirst_us_tog/records/20270102-114534-5f99ce5.md) · [Measurements](pwr_lfirst_us_tog/corners/20270102-114534-5f99ce5/points.json)

[Terminal stress](pwr_lfirst_us_tog/corners/20270102-114534-5f99ce5/stress.csv) passes at 10/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Separately, 9008 peaks exceed the PSP103 warning thresholds and the simulator log holds warnings at 0 points.

| Stress row | Status | Worst signed case | Limit | Points failing |
|---|---|---|---|---|
| SOA.1 | ratified | -3.2850 V VGS on `xlsp2` (`ff_27c_3.15v`) | 3.30 V | 0 |
| SOA.2 | proposed | -3.3028 V VGS on `xlsp2` (`ff_125c_3.15v`) | 3.30 V | 1 |
| SOA.3 | proposed | -3.3028 V VGB on `xlsp2` (`ff_125c_3.15v`) | 3.30 V | 1 |
| SOA.4 | proposed | -3.2817 V VDS on `xng4q` (`ff_-40c_3.15v`) | 3.30 V | 0 |
| SOA.5 | proposed | +3.5048 V VDS on `xng4n` (`sf_-40c_3.15v`) | 3.30 V | 20 |
| SOA.6 | proposed | +3.3028 V VBD on `xlsp1` (`ff_125c_3.15v`) | 3.30 V | 1 |
| SOA.7 | proposed | -0.4467 V VBD on `xbbp4` (`ss_-40c_3.00v`) | 0.30 V | 30 |
| SOA.9 | proposed | +0.3352 V VGS on `xiip2` (`ss_-40c_3.00v`) | 1.65 V | 0 |

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `vout_uv` | UVL.8 | ≤ 0.2 V | 0.001599 V (`ss_-40c_3.15v`) | 45 / 45 | 0 |
| `t_assert` | UVL.10 | ≤ 500 ns | 96.552 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `t_follow` | UVL.11 | ≤ 10000 ns | 1300.5 ns (`tt_-40c_3.00v`) | 45 / 45 | 0 |
| `v_hi_gap` | UVL.7 | ≥ -0.05 V | -1.4286e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `v_lo` | UVL.7 | ≤ 0.05 V | 9.0281e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |

## `pwr_lfirst_us_tog37` — Startup and shutdown at 1 V/us, VDDL rises and falls first, IN = 0.3 <-> 0.7 VDDL(t) at 1 MHz, 1.0 nF load.

[Record](pwr_lfirst_us_tog37/records/20270102-114536-5f99ce5.md) · [Measurements](pwr_lfirst_us_tog37/corners/20270102-114536-5f99ce5/points.json)

[Terminal stress](pwr_lfirst_us_tog37/corners/20270102-114536-5f99ce5/stress.csv) passes at 10/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Separately, 8932 peaks exceed the PSP103 warning thresholds and the simulator log holds warnings at 0 points.

| Stress row | Status | Worst signed case | Limit | Points failing |
|---|---|---|---|---|
| SOA.1 | ratified | -3.2736 V VGS on `xlsp1` (`ff_27c_3.15v`) | 3.30 V | 0 |
| SOA.2 | proposed | -3.2896 V VGS on `xlsp1` (`ff_125c_3.15v`) | 3.30 V | 0 |
| SOA.3 | proposed | -3.2896 V VGB on `xlsp1` (`ff_125c_3.15v`) | 3.30 V | 0 |
| SOA.4 | proposed | -3.2821 V VDS on `xng4q` (`ff_-40c_3.15v`) | 3.30 V | 0 |
| SOA.5 | proposed | +3.5048 V VDS on `xng4n` (`sf_-40c_3.15v`) | 3.30 V | 20 |
| SOA.6 | proposed | +3.2896 V VBD on `xlsp2` (`ff_125c_3.15v`) | 3.30 V | 0 |
| SOA.7 | proposed | -0.4467 V VBD on `xbbp4` (`ss_-40c_3.00v`) | 0.30 V | 30 |
| SOA.9 | proposed | +0.3388 V VGS on `xiip2` (`ss_-40c_3.00v`) | 1.65 V | 0 |

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `vout_uv` | UVL.8 | ≤ 0.2 V | 0.0015988 V (`ss_-40c_3.00v`) | 45 / 45 | 0 |
| `t_assert` | UVL.10 | ≤ 500 ns | 96.605 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `t_follow` | UVL.11 | ≤ 10000 ns | 1300.5 ns (`ff_125c_3.00v`) | 45 / 45 | 0 |
| `v_hi_gap` | UVL.7 | ≥ -0.05 V | -1.4256e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `v_lo` | UVL.7 | ≤ 0.05 V | 9.0295e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |

## `seq_vddh_absent_lo` — VDDH held at 0 V while the other rail cycles at 1 V/us; IN = 0 V held.

[Record](seq_vddh_absent_lo/records/20270102-103135-20420bb.md) · [Measurements](seq_vddh_absent_lo/corners/20270102-103135-20420bb/points.json)

[Terminal stress](seq_vddh_absent_lo/corners/20270102-103135-20420bb/stress.csv) passes at 45/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Separately, 0 peaks exceed the PSP103 warning thresholds and the simulator log holds warnings at 0 points.

| Stress row | Status | Worst signed case | Limit | Points failing |
|---|---|---|---|---|
| SOA.1 | ratified | -1.3200 V VGS on `xiip1` (`tt_125c_3.15v`) | 1.65 V | 0 |
| SOA.2 | proposed | +1.3200 V VGS on `xiin2` (`ss_-40c_3.15v`) | 1.65 V | 0 |
| SOA.3 | proposed | +1.3200 V VGD on `xiip2` (`ss_-40c_3.15v`) | 1.65 V | 0 |
| SOA.4 | proposed | +1.3200 V VDS on `xiin1` (`ss_-40c_3.15v`) | 1.65 V | 0 |
| SOA.5 | proposed | -0.4979 V VDS on `xiip2` (`ss_-40c_2.85v`) | 1.65 V | 0 |
| SOA.6 | proposed | -1.3200 V VBD on `xiin1` (`ss_-40c_3.15v`) | 1.65 V | 0 |
| SOA.7 | proposed | -0.2949 V VBD on `xiip1` (`ss_-40c_3.15v`) | 0.30 V | 0 |
| SOA.9 | proposed | +0.2949 V VGS on `xiip2` (`ss_-40c_3.15v`) | 1.65 V | 0 |

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `out_max` | UVL.8 | ≤ 0.2 V | 2.5718e-08 V (`ss_-40c_3.00v`) | 45 / 45 | 0 |
| `i_in_pk` | IN.2 | ≤ 5 µA | 36.976 nA (`ss_-40c_3.15v`) | 45 / 45 | 0 |
| `i_h_pk` | IN.2 | ≤ 5 µA | 21.144 nA (`ss_-40c_3.15v`) | 45 / 45 | 0 |
| `t_in_over` | IN.2 | ≤ 0 ns | 0 ns (`tt_-40c_2.85v`) | 45 / 45 | 0 |
| `t_h_over` | IN.2 | ≤ 0 ns | 0 ns (`tt_-40c_2.85v`) | 45 / 45 | 0 |
| `i_in_dc_on` | IN.2 | ≤ 5 µA | 0.63349 nA (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `i_in_dc_off` | IN.2 | ≤ 5 µA | 0.070942 nA (`ss_125c_3.15v`) | 45 / 45 | 0 |
| `i_h_dc_on` | IN.2 | ≤ 5 µA | 0.00016236 nA (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `i_h_dc_off` | IN.2 | ≤ 5 µA | 0.022872 nA (`tt_27c_3.15v`) | 45 / 45 | 0 |

## `seq_vddh_absent_lo_ms` — VDDH held at 0 V while the other rail cycles at 1 V/ms; IN = 0 V held.

[Record](seq_vddh_absent_lo_ms/records/20270102-103140-20420bb.md) · [Measurements](seq_vddh_absent_lo_ms/corners/20270102-103140-20420bb/points.json)

[Terminal stress](seq_vddh_absent_lo_ms/corners/20270102-103140-20420bb/stress.csv) passes at 45/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Separately, 0 peaks exceed the PSP103 warning thresholds and the simulator log holds warnings at 0 points.

| Stress row | Status | Worst signed case | Limit | Points failing |
|---|---|---|---|---|
| SOA.1 | ratified | -1.3200 V VGS on `xiip1` (`tt_125c_3.15v`) | 1.65 V | 0 |
| SOA.2 | proposed | -1.3200 V VGS on `xiip1` (`tt_-40c_3.15v`) | 1.65 V | 0 |
| SOA.3 | proposed | -1.3200 V VGB on `xiip1` (`tt_-40c_3.15v`) | 1.65 V | 0 |
| SOA.4 | proposed | -1.3200 V VDS on `xiip2` (`ss_-40c_3.15v`) | 1.65 V | 0 |
| SOA.5 | proposed | -0.2918 V VDS on `xiip2` (`ss_-40c_3.00v`) | 1.65 V | 0 |
| SOA.6 | proposed | +1.3200 V VBD on `xiip2` (`ss_-40c_3.15v`) | 1.65 V | 0 |
| SOA.7 | proposed | -0.1446 V VBD on `xiip1` (`ss_-40c_2.85v`) | 0.30 V | 0 |
| SOA.9 | proposed | +0.1446 V VGS on `xiip2` (`ss_-40c_2.85v`) | 1.65 V | 0 |

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `out_max` | UVL.8 | ≤ 0.2 V | 1.692e-08 V (`ss_-40c_3.00v`) | 45 / 45 | 0 |
| `i_in_pk` | IN.2 | ≤ 5 µA | 0.64292 nA (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `i_h_pk` | IN.2 | ≤ 5 µA | 0.013442 nA (`ss_-40c_3.00v`) | 45 / 45 | 0 |
| `t_in_over` | IN.2 | ≤ 0 ns | 0 ns (`tt_-40c_2.85v`) | 45 / 45 | 0 |
| `t_h_over` | IN.2 | ≤ 0 ns | 0 ns (`tt_-40c_2.85v`) | 45 / 45 | 0 |
| `i_in_dc_on` | IN.2 | ≤ 5 µA | 0.63349 nA (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `i_in_dc_off` | IN.2 | ≤ 5 µA | 4.4335e-05 nA (`fs_-40c_3.15v`) | 45 / 45 | 0 |
| `i_h_dc_on` | IN.2 | ≤ 5 µA | 2.5027e-07 nA (`sf_27c_3.00v`) | 45 / 45 | 0 |
| `i_h_dc_off` | IN.2 | ≤ 5 µA | 3.4205e-05 nA (`fs_27c_3.15v`) | 45 / 45 | 0 |

## `seq_vddh_absent_toggle` — VDDH held at 0 V while the other rail cycles at 1 V/us; IN = 0 <-> 1.32 V at 1 MHz, 1 ns edges.

[Record](seq_vddh_absent_toggle/records/20270102-103133-20420bb.md) · [Measurements](seq_vddh_absent_toggle/corners/20270102-103133-20420bb/points.json)

[Terminal stress](seq_vddh_absent_toggle/corners/20270102-103133-20420bb/stress.csv) passes at 40/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Separately, 0 peaks exceed the PSP103 warning thresholds and the simulator log holds warnings at 0 points.

| Stress row | Status | Worst signed case | Limit | Points failing |
|---|---|---|---|---|
| SOA.1 | ratified | +1.3235 V VGS on `xiin2` (`ss_125c_3.15v`) | 1.65 V | 0 |
| SOA.2 | proposed | +1.3242 V VGS on `xiin2` (`ss_-40c_3.15v`) | 1.65 V | 0 |
| SOA.3 | proposed | +1.3242 V VGB on `xiin2` (`ss_-40c_3.15v`) | 1.65 V | 0 |
| SOA.4 | proposed | +1.3207 V VDS on `xiin1` (`tt_125c_3.15v`) | 1.65 V | 0 |
| SOA.5 | proposed | +1.3344 V VDS on `xiin2` (`ss_-40c_3.15v`) | 1.65 V | 0 |
| SOA.6 | proposed | -1.3344 V VBD on `xiin2` (`ss_-40c_3.15v`) | 1.65 V | 0 |
| SOA.7 | proposed | +0.3132 V VBD on `xlsn1` (`ff_-40c_3.15v`) | 0.30 V | 5 |
| SOA.9 | proposed | +1.3200 V VGS on `xiip1` (`tt_-40c_2.85v`) | 1.65 V | 0 |

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `out_max` | UVL.8 | ≤ 0.2 V | 2.7367e-08 V (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `i_in_pk` | IN.2 | ≤ 1 mA | 34.163 µA (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `i_h_pk` | IN.2 | ≤ 1 mA | 51.616 µA (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `t_in_over` | IN.2 | ≤ 5 ns | 1.2284 ns (`tt_-40c_3.00v`) | 45 / 45 | 0 |
| `t_h_over` | IN.2 | ≤ 5 ns | 0.32817 ns (`ss_-40c_3.00v`) | 45 / 45 | 0 |
| `i_in_dc_on` | IN.2 | ≤ 5 µA | 0.63349 nA (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `i_in_dc_off` | IN.2 | ≤ 5 µA | 0.19941 nA (`sf_125c_3.00v`) | 45 / 45 | 0 |
| `i_h_dc_on` | IN.2 | ≤ 5 µA | 1.2783 nA (`fs_125c_3.15v`) | 45 / 45 | 0 |
| `i_h_dc_off` | IN.2 | ≤ 5 µA | 0.14261 nA (`fs_125c_3.00v`) | 45 / 45 | 0 |

## `seq_vddl_absent_hi` — VDDL held at 0 V while the other rail cycles at 1 V/us; IN = 1.32 V held.

[Record](seq_vddl_absent_hi/records/20270102-103128-20420bb.md) · [Measurements](seq_vddl_absent_hi/corners/20270102-103128-20420bb/points.json)

[Terminal stress](seq_vddl_absent_hi/corners/20270102-103128-20420bb/stress.csv) passes at 15/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Separately, 3645 peaks exceed the PSP103 warning thresholds and the simulator log holds warnings at 0 points.

| Stress row | Status | Worst signed case | Limit | Points failing |
|---|---|---|---|---|
| SOA.1 | ratified | +3.1500 V VGS on `xbbn2` (`sf_27c_3.15v`) | 3.30 V | 0 |
| SOA.2 | proposed | +3.1500 V VGS on `xbbn2` (`sf_-40c_3.15v`) | 3.30 V | 0 |
| SOA.3 | proposed | -3.1500 V VGD on `xng4n` (`sf_125c_3.15v`) | 3.30 V | 0 |
| SOA.4 | proposed | +3.1600 V VDS on `xpg3n` (`fs_125c_3.15v`) | 3.30 V | 0 |
| SOA.5 | proposed | +3.3123 V VDS on `xpg3n` (`sf_-40c_3.15v`) | 3.30 V | 4 |
| SOA.6 | proposed | -3.1500 V VBD on `xbbn3` (`sf_27c_3.15v`) | 3.30 V | 0 |
| SOA.7 | proposed | -0.4468 V VBD on `xbbp4` (`ss_-40c_3.15v`) | 0.30 V | 30 |
| SOA.9 | proposed | +1.3200 V VGS on `xiip1` (`tt_-40c_2.85v`) | 1.65 V | 0 |

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `out_max` | UVL.8 | ≤ 0.2 V | 0.0016541 V (`ss_-40c_2.85v`) | 45 / 45 | 0 |
| `i_in_pk` | IN.2 | ≤ 5 µA | 0.97878 nA (`ff_125c_2.85v`) | 45 / 45 | 0 |
| `i_l_pk` | IN.2 | ≤ 5 µA | 80.456 nA (`ff_125c_3.00v`) | 45 / 45 | 0 |
| `t_in_over` | IN.2 | ≤ 0 ns | 0 ns (`tt_-40c_2.85v`) | 45 / 45 | 0 |
| `t_l_over` | IN.2 | ≤ 0 ns | 0 ns (`tt_-40c_2.85v`) | 45 / 45 | 0 |
| `i_in_dc_on` | IN.2 | ≤ 5 µA | 0.8773 nA (`ff_125c_2.85v`) | 45 / 45 | 0 |
| `i_in_dc_off` | IN.2 | ≤ 5 µA | 0.8773 nA (`ff_125c_2.85v`) | 45 / 45 | 0 |
| `i_l_dc_on` | IN.2 | ≤ 5 µA | 0.78236 nA (`ss_27c_3.15v`) | 45 / 45 | 0 |
| `i_l_dc_off` | IN.2 | ≤ 5 µA | 0.35289 nA (`ss_125c_3.15v`) | 45 / 45 | 0 |

## `seq_vddl_absent_hi_ms` — VDDL held at 0 V while the other rail cycles at 1 V/ms; IN = 1.32 V held.

[Record](seq_vddl_absent_hi_ms/records/20270102-103136-20420bb.md) · [Measurements](seq_vddl_absent_hi_ms/corners/20270102-103136-20420bb/points.json)

[Terminal stress](seq_vddl_absent_hi_ms/corners/20270102-103136-20420bb/stress.csv) passes at 39/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Separately, 3298 peaks exceed the PSP103 warning thresholds and the simulator log holds warnings at 0 points.

| Stress row | Status | Worst signed case | Limit | Points failing |
|---|---|---|---|---|
| SOA.1 | ratified | +3.1500 V VGS on `xcde` (`fs_27c_3.15v`) | 3.30 V | 0 |
| SOA.2 | proposed | +3.1500 V VGS on `xcde` (`ff_-40c_3.15v`) | 3.30 V | 0 |
| SOA.3 | proposed | +3.1500 V VGD on `xcde` (`ff_-40c_3.15v`) | 3.30 V | 0 |
| SOA.4 | proposed | -3.1600 V VDS on `xbbp2` (`tt_-40c_3.15v`) | 3.30 V | 0 |
| SOA.5 | proposed | +3.1667 V VDS on `xng4n` (`sf_-40c_3.15v`) | 3.30 V | 0 |
| SOA.6 | proposed | -3.1500 V VBD on `xlsn1` (`ff_-40c_3.15v`) | 3.30 V | 0 |
| SOA.7 | proposed | -0.3106 V VBD on `xbbp4` (`ss_-40c_2.85v`) | 0.30 V | 6 |
| SOA.9 | proposed | +1.3200 V VGS on `xiip1` (`tt_-40c_2.85v`) | 1.65 V | 0 |

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `out_max` | UVL.8 | ≤ 0.2 V | 0.015526 V (`sf_125c_3.15v`) | 45 / 45 | 0 |
| `i_in_pk` | IN.2 | ≤ 5 µA | 0.87732 nA (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `i_l_pk` | IN.2 | ≤ 5 µA | 0.37673 nA (`sf_-40c_3.15v`) | 45 / 45 | 0 |
| `t_in_over` | IN.2 | ≤ 0 ns | 0 ns (`tt_-40c_2.85v`) | 45 / 45 | 0 |
| `t_l_over` | IN.2 | ≤ 0 ns | 0 ns (`tt_-40c_2.85v`) | 45 / 45 | 0 |
| `i_in_dc_on` | IN.2 | ≤ 5 µA | 0.8773 nA (`ff_125c_3.00v`) | 45 / 45 | 0 |
| `i_in_dc_off` | IN.2 | ≤ 5 µA | 0.8773 nA (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `i_l_dc_on` | IN.2 | ≤ 5 µA | 0.037464 nA (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `i_l_dc_off` | IN.2 | ≤ 5 µA | 0.037464 nA (`ff_125c_2.85v`) | 45 / 45 | 0 |

## `seq_vddl_absent_lo` — VDDL held at 0 V while the other rail cycles at 1 V/us; IN = 0 V held.

[Record](seq_vddl_absent_lo/records/20270102-103131-20420bb.md) · [Measurements](seq_vddl_absent_lo/corners/20270102-103131-20420bb/points.json)

[Terminal stress](seq_vddl_absent_lo/corners/20270102-103131-20420bb/stress.csv) passes at 15/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Separately, 3667 peaks exceed the PSP103 warning thresholds and the simulator log holds warnings at 0 points.

| Stress row | Status | Worst signed case | Limit | Points failing |
|---|---|---|---|---|
| SOA.1 | ratified | +3.1500 V VGS on `xbbn2` (`sf_27c_3.15v`) | 3.30 V | 0 |
| SOA.2 | proposed | +3.1500 V VGS on `xbbn2` (`sf_-40c_3.15v`) | 3.30 V | 0 |
| SOA.3 | proposed | -3.1500 V VGD on `xng4n` (`sf_125c_3.15v`) | 3.30 V | 0 |
| SOA.4 | proposed | +3.1600 V VDS on `xpg3n` (`fs_125c_3.15v`) | 3.30 V | 0 |
| SOA.5 | proposed | +3.3123 V VDS on `xpg3n` (`sf_-40c_3.15v`) | 3.30 V | 4 |
| SOA.6 | proposed | -3.1500 V VBD on `xbbn3` (`sf_-40c_3.15v`) | 3.30 V | 0 |
| SOA.7 | proposed | -0.4464 V VBD on `xbbp4` (`ss_-40c_3.15v`) | 0.30 V | 30 |
| SOA.9 | proposed | +0.0502 V VGS on `xiip2` (`ss_-40c_3.15v`) | 1.65 V | 0 |

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `out_max` | UVL.8 | ≤ 0.2 V | 0.0015997 V (`ss_-40c_2.85v`) | 45 / 45 | 0 |
| `i_in_pk` | IN.2 | ≤ 5 µA | 12.572 nA (`fs_-40c_3.15v`) | 45 / 45 | 0 |
| `i_l_pk` | IN.2 | ≤ 5 µA | 90.301 nA (`sf_125c_3.00v`) | 45 / 45 | 0 |
| `t_in_over` | IN.2 | ≤ 0 ns | 0 ns (`tt_-40c_2.85v`) | 45 / 45 | 0 |
| `t_l_over` | IN.2 | ≤ 0 ns | 0 ns (`tt_-40c_2.85v`) | 45 / 45 | 0 |
| `i_in_dc_on` | IN.2 | ≤ 5 µA | 0.011631 nA (`fs_27c_3.15v`) | 45 / 45 | 0 |
| `i_in_dc_off` | IN.2 | ≤ 5 µA | 0.015805 nA (`sf_27c_3.15v`) | 45 / 45 | 0 |
| `i_l_dc_on` | IN.2 | ≤ 5 µA | 0.82756 nA (`ss_27c_3.15v`) | 45 / 45 | 0 |
| `i_l_dc_off` | IN.2 | ≤ 5 µA | 0.57922 nA (`sf_27c_3.15v`) | 45 / 45 | 0 |

## `seq_vddl_absent_lo_ms` — VDDL held at 0 V while the other rail cycles at 1 V/ms; IN = 0 V held.

[Record](seq_vddl_absent_lo_ms/records/20270102-103138-20420bb.md) · [Measurements](seq_vddl_absent_lo_ms/corners/20270102-103138-20420bb/points.json)

[Terminal stress](seq_vddl_absent_lo_ms/corners/20270102-103138-20420bb/stress.csv) passes at 39/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Separately, 3262 peaks exceed the PSP103 warning thresholds and the simulator log holds warnings at 0 points.

| Stress row | Status | Worst signed case | Limit | Points failing |
|---|---|---|---|---|
| SOA.1 | ratified | +3.1500 V VGS on `xcde` (`sf_27c_3.15v`) | 3.30 V | 0 |
| SOA.2 | proposed | +3.1500 V VGS on `xcde` (`ff_-40c_3.15v`) | 3.30 V | 0 |
| SOA.3 | proposed | +3.1500 V VGD on `xcde` (`ff_-40c_3.15v`) | 3.30 V | 0 |
| SOA.4 | proposed | -3.1600 V VDS on `xbbp2` (`tt_-40c_3.15v`) | 3.30 V | 0 |
| SOA.5 | proposed | +3.1667 V VDS on `xng4n` (`sf_-40c_3.15v`) | 3.30 V | 0 |
| SOA.6 | proposed | -3.1500 V VBD on `xlsn1` (`ff_-40c_3.15v`) | 3.30 V | 0 |
| SOA.7 | proposed | -0.3105 V VBD on `xbbp4` (`ss_-40c_2.85v`) | 0.30 V | 6 |
| SOA.9 | proposed | -0.0245 V VGS on `xiin2` (`ss_-40c_3.15v`) | 1.65 V | 0 |

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `out_max` | UVL.8 | ≤ 0.2 V | 0.015526 V (`sf_125c_3.00v`) | 45 / 45 | 0 |
| `i_in_pk` | IN.2 | ≤ 5 µA | 0.015328 nA (`fs_-40c_3.00v`) | 45 / 45 | 0 |
| `i_l_pk` | IN.2 | ≤ 5 µA | 0.38388 nA (`sf_-40c_3.15v`) | 45 / 45 | 0 |
| `t_in_over` | IN.2 | ≤ 0 ns | 0 ns (`tt_-40c_2.85v`) | 45 / 45 | 0 |
| `t_l_over` | IN.2 | ≤ 0 ns | 0 ns (`tt_-40c_2.85v`) | 45 / 45 | 0 |
| `i_in_dc_on` | IN.2 | ≤ 5 µA | 4.0785e-06 nA (`fs_-40c_3.15v`) | 45 / 45 | 0 |
| `i_in_dc_off` | IN.2 | ≤ 5 µA | 1.5542e-06 nA (`tt_-40c_3.15v`) | 45 / 45 | 0 |
| `i_l_dc_on` | IN.2 | ≤ 5 µA | 0.0005518 nA (`ss_-40c_3.15v`) | 45 / 45 | 0 |
| `i_l_dc_off` | IN.2 | ≤ 5 µA | 0.00014836 nA (`sf_-40c_3.15v`) | 45 / 45 | 0 |

## `seq_vddl_absent_toggle` — VDDL held at 0 V while the other rail cycles at 1 V/us; IN = 0 <-> 1.32 V at 1 MHz, 1 ns edges.

[Record](seq_vddl_absent_toggle/records/20270102-103127-20420bb.md) · [Measurements](seq_vddl_absent_toggle/corners/20270102-103127-20420bb/points.json)

[Terminal stress](seq_vddl_absent_toggle/corners/20270102-103127-20420bb/stress.csv) passes at 14/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Separately, 4411 peaks exceed the PSP103 warning thresholds and the simulator log holds warnings at 0 points.

| Stress row | Status | Worst signed case | Limit | Points failing |
|---|---|---|---|---|
| SOA.1 | ratified | +3.1505 V VGS on `xlsn4` (`ss_27c_3.15v`) | 3.30 V | 0 |
| SOA.2 | proposed | +3.1505 V VGS on `xlsn4` (`ss_-40c_3.15v`) | 3.30 V | 0 |
| SOA.3 | proposed | -3.1552 V VGD on `xlsn1` (`sf_125c_3.15v`) | 3.30 V | 0 |
| SOA.4 | proposed | +3.1600 V VDS on `xpg3n` (`fs_125c_3.15v`) | 3.30 V | 0 |
| SOA.5 | proposed | +3.3124 V VDS on `xpg3n` (`sf_-40c_3.15v`) | 3.30 V | 4 |
| SOA.6 | proposed | -3.1505 V VBD on `xlsn1` (`ss_27c_3.15v`) | 3.30 V | 0 |
| SOA.7 | proposed | -0.4480 V VBD on `xbbp4` (`ss_-40c_3.15v`) | 0.30 V | 31 |
| SOA.9 | proposed | +1.3200 V VGS on `xiip1` (`tt_-40c_2.85v`) | 1.65 V | 0 |

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `out_max` | UVL.8 | ≤ 0.2 V | 0.0016738 V (`ss_-40c_3.00v`) | 45 / 45 | 0 |
| `i_in_pk` | IN.2 | ≤ 1 mA | 15.395 µA (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `i_l_pk` | IN.2 | ≤ 1 mA | 8.4184 µA (`ff_-40c_3.00v`) | 45 / 45 | 0 |
| `t_in_over` | IN.2 | ≤ 5 ns | 1 ns (`fs_-40c_3.00v`) | 45 / 45 | 0 |
| `t_l_over` | IN.2 | ≤ 5 ns | 0.61599 ns (`tt_27c_3.00v`) | 45 / 45 | 0 |
| `i_in_dc_on` | IN.2 | ≤ 5 µA | 0.1938 nA (`sf_125c_2.85v`) | 45 / 45 | 0 |
| `i_in_dc_off` | IN.2 | ≤ 5 µA | 0.19905 nA (`sf_125c_3.15v`) | 45 / 45 | 0 |
| `i_l_dc_on` | IN.2 | ≤ 5 µA | 2.863 nA (`sf_125c_2.85v`) | 45 / 45 | 0 |
| `i_l_dc_off` | IN.2 | ≤ 5 µA | 3.0507 nA (`sf_125c_3.15v`) | 45 / 45 | 0 |

## `step_vddh_07` — VDDH falls at 1 V/us to 0.3 V below its measured threshold, IN = 0.7 VDDL, 1.0 nF load.

[Record](step_vddh_07/records/20270102-103414-ba2e9c6.md) · [Measurements](step_vddh_07/corners/20270102-103414-ba2e9c6/points.json)

[Terminal stress](step_vddh_07/corners/20270102-103414-ba2e9c6/stress.csv) passes at 36/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Separately, 4979 peaks exceed the PSP103 warning thresholds and the simulator log holds warnings at 0 points.

| Stress row | Status | Worst signed case | Limit | Points failing |
|---|---|---|---|---|
| SOA.1 | ratified | +3.1500 V VGS on `xlsn3` (`fs_27c_3.15v`) | 3.30 V | 0 |
| SOA.2 | proposed | +3.1500 V VGS on `xbbn4` (`ff_-40c_3.15v`) | 3.30 V | 0 |
| SOA.3 | proposed | -3.1502 V VGD on `xopm` (`ss_125c_3.15v`) | 3.30 V | 0 |
| SOA.4 | proposed | -3.1600 V VDS on `xbbp4` (`ss_125c_3.15v`) | 3.30 V | 0 |
| SOA.5 | proposed | -3.4114 V VDS on `xbbp4` (`ss_-40c_3.15v`) | 3.30 V | 9 |
| SOA.6 | proposed | -3.1500 V VBD on `xbbn1` (`ff_-40c_3.15v`) | 3.30 V | 0 |
| SOA.7 | proposed | -0.2707 V VBD on `xbbp3` (`sf_-40c_3.15v`) | 0.30 V | 0 |
| SOA.9 | proposed | -0.0384 V VGS on `xiin2` (`ss_-40c_2.85v`) | 1.65 V | 0 |

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `out_before_gap` | UVL.8 | ≥ -0.05 V | -1.4409e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `t_assert` | UVL.10 | ≤ 500 ns | 412.03 ns (`fs_125c_3.15v`) | 45 / 45 | 0 |
| `vout_post` | UVL.8 | ≤ 0.2 V | 7.7971e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |

## `step_vddh_hi` — VDDH falls at 1 V/us to 0.3 V below its measured threshold, IN = VDDL, 1.0 nF load.

[Record](step_vddh_hi/records/20270102-103413-ba2e9c6.md) · [Measurements](step_vddh_hi/corners/20270102-103413-ba2e9c6/points.json)

[Terminal stress](step_vddh_hi/corners/20270102-103413-ba2e9c6/stress.csv) passes at 36/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Separately, 5002 peaks exceed the PSP103 warning thresholds and the simulator log holds warnings at 0 points.

| Stress row | Status | Worst signed case | Limit | Points failing |
|---|---|---|---|---|
| SOA.1 | ratified | +3.1500 V VGS on `xlsn3` (`ss_27c_3.15v`) | 3.30 V | 0 |
| SOA.2 | proposed | +3.1500 V VGS on `xbbn4` (`ff_-40c_3.15v`) | 3.30 V | 0 |
| SOA.3 | proposed | -3.1502 V VGD on `xopm` (`ss_125c_3.15v`) | 3.30 V | 0 |
| SOA.4 | proposed | -3.1600 V VDS on `xbbp4` (`ss_125c_3.15v`) | 3.30 V | 0 |
| SOA.5 | proposed | -3.4114 V VDS on `xbbp4` (`ss_-40c_3.15v`) | 3.30 V | 9 |
| SOA.6 | proposed | -3.1500 V VBD on `xbbn1` (`ff_-40c_3.15v`) | 3.30 V | 0 |
| SOA.7 | proposed | -0.2708 V VBD on `xbbp3` (`sf_-40c_3.15v`) | 0.30 V | 0 |
| SOA.9 | proposed | -0.0141 V VGS on `xiin2` (`sf_-40c_2.85v`) | 1.65 V | 0 |

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `out_before_gap` | UVL.8 | ≥ -0.05 V | -1.4409e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `t_assert` | UVL.10 | ≤ 500 ns | 412.05 ns (`fs_125c_2.85v`) | 45 / 45 | 0 |
| `vout_post` | UVL.8 | ≤ 0.2 V | 7.7971e-07 V (`ff_125c_3.00v`) | 45 / 45 | 0 |

## `step_vddl_07` — VDDL falls at 1 V/us to 0.3 V below its measured threshold, IN = 0.7 VDDL, 1.0 nF load.

[Record](step_vddl_07/records/20270102-105033-1307b53.md) · [Measurements](step_vddl_07/corners/20270102-105033-1307b53/points.json)

[Terminal stress](step_vddl_07/corners/20270102-105033-1307b53/stress.csv) passes at 45/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Separately, 8896 peaks exceed the PSP103 warning thresholds and the simulator log holds warnings at 1 points.

| Stress row | Status | Worst signed case | Limit | Points failing |
|---|---|---|---|---|
| SOA.1 | ratified | -3.2223 V VGS on `xng4p` (`fs_27c_3.15v`) | 3.30 V | 0 |
| SOA.2 | proposed | -3.2226 V VGS on `xng4p` (`fs_-40c_3.15v`) | 3.30 V | 0 |
| SOA.3 | proposed | +3.2807 V VGB on `xpg3n` (`ss_-40c_3.15v`) | 3.30 V | 0 |
| SOA.4 | proposed | +3.2360 V VDS on `xpg2n` (`ss_-40c_3.15v`) | 3.30 V | 0 |
| SOA.5 | proposed | +3.2807 V VDS on `xpg2n` (`ss_-40c_3.15v`) | 3.30 V | 0 |
| SOA.6 | proposed | -3.2807 V VBD on `xpg2n` (`ss_-40c_3.15v`) | 3.30 V | 0 |
| SOA.7 | proposed | +0.1473 V VBD on `xiin1` (`ss_-40c_2.85v`) | 0.30 V | 0 |
| SOA.9 | proposed | -0.1473 V VGS on `xiin2` (`ss_-40c_2.85v`) | 1.65 V | 0 |

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `out_before_gap` | UVL.8 | ≥ -0.05 V | -1.4409e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `t_assert` | UVL.10 | ≤ 500 ns | 97.363 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `vout_post` | UVL.8 | ≤ 0.2 V | 7.3854e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |

## `step_vddl_hi` — VDDL falls at 1 V/us to 0.3 V below its measured threshold, IN = VDDL, 1.0 nF load.

[Record](step_vddl_hi/records/20270102-105032-1307b53.md) · [Measurements](step_vddl_hi/corners/20270102-105032-1307b53/points.json)

[Terminal stress](step_vddl_hi/corners/20270102-105032-1307b53/stress.csv) passes at 45/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Separately, 8888 peaks exceed the PSP103 warning thresholds and the simulator log holds warnings at 1 points.

| Stress row | Status | Worst signed case | Limit | Points failing |
|---|---|---|---|---|
| SOA.1 | ratified | -3.2223 V VGS on `xng4p` (`fs_27c_3.15v`) | 3.30 V | 0 |
| SOA.2 | proposed | -3.2225 V VGS on `xng4p` (`fs_-40c_3.15v`) | 3.30 V | 0 |
| SOA.3 | proposed | +3.2804 V VGB on `xpg3n` (`ss_-40c_3.15v`) | 3.30 V | 0 |
| SOA.4 | proposed | +3.2356 V VDS on `xpg2n` (`ss_27c_3.15v`) | 3.30 V | 0 |
| SOA.5 | proposed | +3.2804 V VDS on `xpg2n` (`ss_-40c_3.15v`) | 3.30 V | 0 |
| SOA.6 | proposed | -3.2804 V VBD on `xpg2n` (`ss_-40c_3.15v`) | 3.30 V | 0 |
| SOA.7 | proposed | -0.1304 V VBD on `xpg2p` (`ss_-40c_3.15v`) | 0.30 V | 0 |
| SOA.9 | proposed | -0.0511 V VGS on `xiin2` (`ff_-40c_3.15v`) | 1.65 V | 0 |

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `out_before_gap` | UVL.8 | ≥ -0.05 V | -1.4409e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `t_assert` | UVL.10 | ≤ 500 ns | 98.016 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `vout_post` | UVL.8 | ≤ 0.2 V | 7.3854e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |

## `sw_full_l0` — Switching, IN 0 <-> vddl_val, 0/0/0 H in OUT/VDDH/GND leads, 1.0 nF.

[Record](sw_full_l0/records/20270102-103108-6433b02.md) · [Measurements](sw_full_l0/corners/20270102-103108-6433b02/points.json)

[Terminal stress](sw_full_l0/corners/20270102-103108-6433b02/stress.csv) passes at 44/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Separately, 7870 peaks exceed the PSP103 warning thresholds and the simulator log holds warnings at 0 points.

| Stress row | Status | Worst signed case | Limit | Points failing |
|---|---|---|---|---|
| SOA.1 | ratified | -3.2863 V VGS on `xlsp2` (`ff_27c_3.15v`) | 3.30 V | 0 |
| SOA.2 | proposed | -3.3039 V VGS on `xlsp2` (`ff_125c_3.15v`) | 3.30 V | 1 |
| SOA.3 | proposed | -3.3039 V VGB on `xlsp2` (`ff_125c_3.15v`) | 3.30 V | 1 |
| SOA.4 | proposed | -3.2841 V VDS on `xng4q` (`ff_-40c_3.15v`) | 3.30 V | 0 |
| SOA.5 | proposed | -3.3039 V VDS on `xlsp1` (`ff_125c_3.15v`) | 3.30 V | 1 |
| SOA.6 | proposed | +3.3039 V VBD on `xlsp1` (`ff_125c_3.15v`) | 3.30 V | 1 |
| SOA.7 | proposed | +0.1539 V VBD on `xlsn1` (`ff_125c_3.15v`) | 0.30 V | 0 |
| SOA.9 | proposed | +2.0254 V VGS on `xbbp2` (`fs_-40c_3.15v`) | 3.30 V | 0 |

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `t_pd_r` | TIM.1 | > 0 ns, ≤ 20 ns | 16.628 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `t_pd_f` | TIM.1 | > 0 ns, ≤ 20 ns | 18.235 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `t_rise` | TIM.2 | > 0 ns, ≤ 18 ns | 15.978 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `t_fall` | TIM.3 | > 0 ns, ≤ 18 ns | 14.505 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `v_hi_gap` | TIM.4 | ≥ -0.05 V | -1.4409e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `v_lo` | TIM.4 | ≤ 0.05 V | 9.0314e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `dt_r` | DT.1 | ≥ 0.5 ns, ≤ 5 ns | 0.63623 ns (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `dt_f` | DT.1 | ≥ 0.5 ns, ≤ 5 ns | 0.5076 ns (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `q_st_r` | ST.1 | ≤ 150 pC | 0.049989 pC (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `q_st_f` | ST.1 | ≤ 150 pC | 0.11937 pC (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `i_st_r` | ST.2 | ≤ 50 mA | 682.36 µA (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `i_st_f` | ST.2 | ≤ 50 mA | 372.12 µA (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `out_min` | §1 excursion (G1) | ≥ -0.15 V | -0.0037574 V (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `out_max_gap` | §1 excursion (G1) | ≤ 0.15 V | 0.0060455 V (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `out_max` | §1 excursion (G1) | ≤ 3.3 V | 3.156 V (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `i_src` | DRV.1 | ≥ 150 mA | 231.52 mA (`ss_27c_2.85v`) | 15 / 15 | 0 |
| `i_sink` | DRV.2 | ≥ 200 mA | 266.89 mA (`ss_27c_2.85v`) | 15 / 15 | 0 |

## `sw_full_l1` — Switching, IN 0 <-> vddl_val, 1n/1n/1n H in OUT/VDDH/GND leads, 1.0 nF.

[Record](sw_full_l1/records/20270102-103104-6433b02.md) · [Measurements](sw_full_l1/corners/20270102-103104-6433b02/points.json)

[Terminal stress](sw_full_l1/corners/20270102-103104-6433b02/stress.csv) passes at 44/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Separately, 8084 peaks exceed the PSP103 warning thresholds and the simulator log holds warnings at 0 points.

| Stress row | Status | Worst signed case | Limit | Points failing |
|---|---|---|---|---|
| SOA.1 | ratified | -3.2829 V VGS on `xlsp2` (`ff_27c_3.15v`) | 3.30 V | 0 |
| SOA.2 | proposed | -3.3007 V VGS on `xlsp2` (`ff_125c_3.15v`) | 3.30 V | 1 |
| SOA.3 | proposed | -3.3007 V VGB on `xlsp2` (`ff_125c_3.15v`) | 3.30 V | 1 |
| SOA.4 | proposed | -3.2914 V VDS on `xng4q` (`ff_-40c_3.15v`) | 3.30 V | 0 |
| SOA.5 | proposed | -3.3007 V VDS on `xlsp1` (`ff_125c_3.15v`) | 3.30 V | 1 |
| SOA.6 | proposed | +3.3007 V VBD on `xlsp1` (`ff_125c_3.15v`) | 3.30 V | 1 |
| SOA.7 | proposed | +0.1534 V VBD on `xlsn1` (`ff_125c_3.15v`) | 0.30 V | 0 |
| SOA.9 | proposed | +2.0262 V VGS on `xbbp2` (`fs_-40c_3.15v`) | 3.30 V | 0 |

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `t_pd_r` | TIM.1 | > 0 ns, ≤ 20 ns | 16.83 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `t_pd_f` | TIM.1 | > 0 ns, ≤ 20 ns | 18.449 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `t_rise` | TIM.2 | > 0 ns, ≤ 18 ns | 16.197 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `t_fall` | TIM.3 | > 0 ns, ≤ 18 ns | 14.755 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `v_hi_gap` | TIM.4 | ≥ -0.05 V | -1.4409e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `v_lo` | TIM.4 | ≤ 0.05 V | 9.0314e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `dt_r` | DT.1 | ≥ 0.5 ns, ≤ 5 ns | 0.64063 ns (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `dt_f` | DT.1 | ≥ 0.5 ns, ≤ 5 ns | 0.49246 ns (`ff_-40c_3.15v`) | 44 / 45 | 0 |
| `out_min` | §1 excursion (G1) | ≥ -0.15 V | -0.10317 V (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `out_max_gap` | §1 excursion (G1) | ≤ 0.15 V | 0.087882 V (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `out_max` | §1 excursion (G1) | ≤ 3.3 V | 3.229 V (`ff_-40c_3.15v`) | 45 / 45 | 0 |

## `sw_full_l2` — Switching, IN 0 <-> vddl_val, 2n/2n/2n H in OUT/VDDH/GND leads, 1.0 nF.

[Record](sw_full_l2/records/20270102-103103-6433b02.md) · [Measurements](sw_full_l2/corners/20270102-103103-6433b02/points.json)

[Terminal stress](sw_full_l2/corners/20270102-103103-6433b02/stress.csv) passes at 45/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Separately, 8144 peaks exceed the PSP103 warning thresholds and the simulator log holds warnings at 0 points.

| Stress row | Status | Worst signed case | Limit | Points failing |
|---|---|---|---|---|
| SOA.1 | ratified | -3.2806 V VGS on `xlsp2` (`ff_27c_3.15v`) | 3.30 V | 0 |
| SOA.2 | proposed | -3.2981 V VGS on `xlsp2` (`ff_125c_3.15v`) | 3.30 V | 0 |
| SOA.3 | proposed | -3.2989 V VGD on `xbbn1` (`ff_125c_3.15v`) | 3.30 V | 0 |
| SOA.4 | proposed | -3.2908 V VDS on `xng4q` (`ff_-40c_3.15v`) | 3.30 V | 0 |
| SOA.5 | proposed | -3.2981 V VDS on `xlsp1` (`ff_125c_3.15v`) | 3.30 V | 0 |
| SOA.6 | proposed | +3.2981 V VBD on `xlsp1` (`ff_125c_3.15v`) | 3.30 V | 0 |
| SOA.7 | proposed | +0.1554 V VBD on `xclm` (`fs_-40c_3.15v`) | 0.30 V | 0 |
| SOA.9 | proposed | +2.0184 V VGS on `xbbp2` (`fs_-40c_3.15v`) | 3.30 V | 0 |

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `t_pd_r` | TIM.1 | > 0 ns, ≤ 20 ns | 17.017 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `t_pd_f` | TIM.1 | > 0 ns, ≤ 20 ns | 18.64 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `t_rise` | TIM.2 | > 0 ns, ≤ 18 ns | 16.517 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `t_fall` | TIM.3 | > 0 ns, ≤ 18 ns | 15.058 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `v_hi_gap` | TIM.4 | ≥ -0.05 V | -1.4409e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `v_lo` | TIM.4 | ≤ 0.05 V | 9.0314e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `dt_r` | DT.1 | ≥ 0.5 ns, ≤ 5 ns | 0.65166 ns (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `dt_f` | DT.1 | ≥ 0.5 ns, ≤ 5 ns | 0.50568 ns (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `out_min` | §1 excursion (G1) | ≥ -0.15 V | -0.15537 V (`fs_-40c_3.15v`) | 44 / 45 | 0 |
| `out_max_gap` | §1 excursion (G1) | ≤ 0.15 V | 0.13505 V (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `out_max` | §1 excursion (G1) | ≤ 3.3 V | 3.2883 V (`ff_-40c_3.15v`) | 45 / 45 | 0 |

## `sw_full_lg2` — Switching, IN 0 <-> vddl_val, 0/0/2n H in OUT/VDDH/GND leads, 1.0 nF.

[Record](sw_full_lg2/records/20270102-103107-6433b02.md) · [Measurements](sw_full_lg2/corners/20270102-103107-6433b02/points.json)

[Terminal stress](sw_full_lg2/corners/20270102-103107-6433b02/stress.csv) passes at 45/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Separately, 8153 peaks exceed the PSP103 warning thresholds and the simulator log holds warnings at 1 points.

| Stress row | Status | Worst signed case | Limit | Points failing |
|---|---|---|---|---|
| SOA.1 | ratified | -3.2801 V VGS on `xlsp2` (`ff_27c_3.15v`) | 3.30 V | 0 |
| SOA.2 | proposed | -3.2968 V VGS on `xlsp2` (`ff_125c_3.15v`) | 3.30 V | 0 |
| SOA.3 | proposed | -3.2977 V VGD on `xbbn1` (`ff_125c_3.15v`) | 3.30 V | 0 |
| SOA.4 | proposed | +3.2778 V VDS on `xlsn3` (`ss_-40c_3.15v`) | 3.30 V | 0 |
| SOA.5 | proposed | -3.2968 V VDS on `xlsp1` (`ff_125c_3.15v`) | 3.30 V | 0 |
| SOA.6 | proposed | +3.2968 V VBD on `xlsp1` (`ff_125c_3.15v`) | 3.30 V | 0 |
| SOA.7 | proposed | +0.1521 V VBD on `xlsn1` (`ff_125c_3.15v`) | 0.30 V | 0 |
| SOA.9 | proposed | +2.0152 V VGS on `xbbp2` (`fs_-40c_3.15v`) | 3.30 V | 0 |

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `t_pd_r` | TIM.1 | > 0 ns, ≤ 20 ns | 16.634 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `t_pd_f` | TIM.1 | > 0 ns, ≤ 20 ns | 18.533 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `t_rise` | TIM.2 | > 0 ns, ≤ 18 ns | 16.015 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `t_fall` | TIM.3 | > 0 ns, ≤ 18 ns | 14.563 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `v_hi_gap` | TIM.4 | ≥ -0.05 V | -1.4409e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `v_lo` | TIM.4 | ≤ 0.05 V | 9.0314e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `dt_r` | DT.1 | ≥ 0.5 ns, ≤ 5 ns | 0.6432 ns (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `dt_f` | DT.1 | ≥ 0.5 ns, ≤ 5 ns | 0.50506 ns (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `out_min` | §1 excursion (G1) | ≥ -0.15 V | -0.10695 V (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `out_max_gap` | §1 excursion (G1) | ≤ 0.15 V | 0.0060658 V (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `out_max` | §1 excursion (G1) | ≤ 3.3 V | 3.1682 V (`ff_-40c_3.15v`) | 45 / 45 | 0 |

## `sw_full_lh2` — Switching, IN 0 <-> vddl_val, 0/2n/0 H in OUT/VDDH/GND leads, 1.0 nF.

[Record](sw_full_lh2/records/20270102-103106-6433b02.md) · [Measurements](sw_full_lh2/corners/20270102-103106-6433b02/points.json)

[Terminal stress](sw_full_lh2/corners/20270102-103106-6433b02/stress.csv) passes at 43/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Separately, 8133 peaks exceed the PSP103 warning thresholds and the simulator log holds warnings at 1 points.

| Stress row | Status | Worst signed case | Limit | Points failing |
|---|---|---|---|---|
| SOA.1 | ratified | -3.2857 V VGS on `xlsp2` (`ff_27c_3.15v`) | 3.30 V | 0 |
| SOA.2 | proposed | -3.3034 V VGS on `xlsp2` (`ff_125c_3.15v`) | 3.30 V | 1 |
| SOA.3 | proposed | -3.3034 V VGB on `xlsp2` (`ff_125c_3.15v`) | 3.30 V | 1 |
| SOA.4 | proposed | -3.2808 V VDS on `xlsp1` (`ss_125c_3.15v`) | 3.30 V | 0 |
| SOA.5 | proposed | -3.3101 V VDS on `xng4p` (`ff_-40c_3.15v`) | 3.30 V | 2 |
| SOA.6 | proposed | +3.3101 V VBD on `xng4p` (`ff_-40c_3.15v`) | 3.30 V | 2 |
| SOA.7 | proposed | +0.1536 V VBD on `xlsn1` (`ff_125c_3.15v`) | 0.30 V | 0 |
| SOA.9 | proposed | +2.0194 V VGS on `xbbp2` (`fs_-40c_3.15v`) | 3.30 V | 0 |

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `t_pd_r` | TIM.1 | > 0 ns, ≤ 20 ns | 16.917 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `t_pd_f` | TIM.1 | > 0 ns, ≤ 20 ns | 18.236 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `t_rise` | TIM.2 | > 0 ns, ≤ 18 ns | 16.017 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `t_fall` | TIM.3 | > 0 ns, ≤ 18 ns | 14.537 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `v_hi_gap` | TIM.4 | ≥ -0.05 V | -1.4409e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `v_lo` | TIM.4 | ≤ 0.05 V | 9.0314e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `dt_r` | DT.1 | ≥ 0.5 ns, ≤ 5 ns | 0.64434 ns (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `dt_f` | DT.1 | ≥ 0.5 ns, ≤ 5 ns | 0.50255 ns (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `out_min` | §1 excursion (G1) | ≥ -0.15 V | -0.0039347 V (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `out_max_gap` | §1 excursion (G1) | ≤ 0.15 V | 0.030459 V (`sf_-40c_3.00v`) | 45 / 45 | 0 |
| `out_max` | §1 excursion (G1) | ≤ 3.3 V | 3.1547 V (`ss_125c_3.15v`) | 45 / 45 | 0 |

## `sw_full_lo2` — Switching, IN 0 <-> vddl_val, 2n/0/0 H in OUT/VDDH/GND leads, 1.0 nF.

[Record](sw_full_lo2/records/20270102-103105-6433b02.md) · [Measurements](sw_full_lo2/corners/20270102-103105-6433b02/points.json)

[Terminal stress](sw_full_lo2/corners/20270102-103105-6433b02/stress.csv) passes at 44/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Separately, 7910 peaks exceed the PSP103 warning thresholds and the simulator log holds warnings at 0 points.

| Stress row | Status | Worst signed case | Limit | Points failing |
|---|---|---|---|---|
| SOA.1 | ratified | -3.2852 V VGS on `xlsp2` (`ff_27c_3.15v`) | 3.30 V | 0 |
| SOA.2 | proposed | -3.3032 V VGS on `xlsp2` (`ff_125c_3.15v`) | 3.30 V | 1 |
| SOA.3 | proposed | -3.3032 V VGB on `xlsp2` (`ff_125c_3.15v`) | 3.30 V | 1 |
| SOA.4 | proposed | -3.2888 V VDS on `xng4q` (`ff_-40c_3.15v`) | 3.30 V | 0 |
| SOA.5 | proposed | -3.3032 V VDS on `xlsp1` (`ff_125c_3.15v`) | 3.30 V | 1 |
| SOA.6 | proposed | +3.3032 V VBD on `xlsp1` (`ff_125c_3.15v`) | 3.30 V | 1 |
| SOA.7 | proposed | +0.1532 V VBD on `xlsn1` (`ff_125c_3.15v`) | 0.30 V | 0 |
| SOA.9 | proposed | +2.0229 V VGS on `xbbp2` (`fs_-40c_3.15v`) | 3.30 V | 0 |

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `t_pd_r` | TIM.1 | > 0 ns, ≤ 20 ns | 16.735 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `t_pd_f` | TIM.1 | > 0 ns, ≤ 20 ns | 18.366 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `t_rise` | TIM.2 | > 0 ns, ≤ 18 ns | 16.437 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `t_fall` | TIM.3 | > 0 ns, ≤ 18 ns | 14.987 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `v_hi_gap` | TIM.4 | ≥ -0.05 V | -1.4409e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `v_lo` | TIM.4 | ≤ 0.05 V | 9.0314e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `dt_r` | DT.1 | ≥ 0.5 ns, ≤ 5 ns | 0.62953 ns (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `dt_f` | DT.1 | ≥ 0.5 ns, ≤ 5 ns | 0.50306 ns (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `out_min` | §1 excursion (G1) | ≥ -0.15 V | -0.075306 V (`sf_-40c_3.15v`) | 45 / 45 | 0 |
| `out_max_gap` | §1 excursion (G1) | ≤ 0.15 V | 0.11301 V (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `out_max` | §1 excursion (G1) | ≤ 3.3 V | 3.2629 V (`ff_-40c_3.15v`) | 45 / 45 | 0 |

## `sw_lim_l0` — Switching, IN 0.3*vddl_val <-> 0.7*vddl_val, 0/0/0 H in OUT/VDDH/GND leads, 1.0 nF.

[Record](sw_lim_l0/records/20270102-103109-6433b02.md) · [Measurements](sw_lim_l0/corners/20270102-103109-6433b02/points.json)

[Terminal stress](sw_lim_l0/corners/20270102-103109-6433b02/stress.csv) passes at 45/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Separately, 7852 peaks exceed the PSP103 warning thresholds and the simulator log holds warnings at 0 points.

| Stress row | Status | Worst signed case | Limit | Points failing |
|---|---|---|---|---|
| SOA.1 | ratified | -3.2737 V VGS on `xlsp1` (`ff_27c_3.15v`) | 3.30 V | 0 |
| SOA.2 | proposed | -3.2892 V VGS on `xlsp1` (`ff_125c_3.15v`) | 3.30 V | 0 |
| SOA.3 | proposed | -3.2892 V VGB on `xlsp1` (`ff_125c_3.15v`) | 3.30 V | 0 |
| SOA.4 | proposed | -3.2841 V VDS on `xng4q` (`ff_-40c_3.15v`) | 3.30 V | 0 |
| SOA.5 | proposed | -3.2892 V VDS on `xlsp2` (`ff_125c_3.15v`) | 3.30 V | 0 |
| SOA.6 | proposed | +3.2892 V VBD on `xlsp2` (`ff_125c_3.15v`) | 3.30 V | 0 |
| SOA.7 | proposed | +0.1392 V VBD on `xlsn2` (`ff_125c_3.15v`) | 0.30 V | 0 |
| SOA.9 | proposed | +2.0236 V VGS on `xbbp2` (`fs_-40c_3.15v`) | 3.30 V | 0 |

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `t_pd_r` | TIM.1 | > 0 ns, ≤ 20 ns | 17.01 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `t_pd_f` | TIM.1 | > 0 ns, ≤ 20 ns | 18.618 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `t_rise` | TIM.2 | > 0 ns, ≤ 18 ns | 15.978 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `t_fall` | TIM.3 | > 0 ns, ≤ 18 ns | 14.505 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `v_hi_gap` | TIM.4 | ≥ -0.05 V | -1.4409e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `v_lo` | TIM.4 | ≤ 0.05 V | 9.0314e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `dt_r` | DT.1 | ≥ 0.5 ns, ≤ 5 ns | 0.63624 ns (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `dt_f` | DT.1 | ≥ 0.5 ns, ≤ 5 ns | 0.5076 ns (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `q_st_r` | ST.1 | ≤ 150 pC | 0.050018 pC (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `q_st_f` | ST.1 | ≤ 150 pC | 0.11936 pC (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `i_st_r` | ST.2 | ≤ 50 mA | 682.61 µA (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `i_st_f` | ST.2 | ≤ 50 mA | 372.56 µA (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `out_min` | §1 excursion (G1) | ≥ -0.15 V | -0.0037576 V (`fs_125c_3.15v`) | 45 / 45 | 0 |
| `out_max_gap` | §1 excursion (G1) | ≤ 0.15 V | 0.0060451 V (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `out_max` | §1 excursion (G1) | ≤ 3.3 V | 3.156 V (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `i_src` | DRV.1 | ≥ 150 mA | 231.52 mA (`ss_27c_2.85v`) | 15 / 15 | 0 |
| `i_sink` | DRV.2 | ≥ 200 mA | 266.88 mA (`ss_27c_2.85v`) | 15 / 15 | 0 |

## `sw_lim_l1` — Switching, IN 0.3*vddl_val <-> 0.7*vddl_val, 1n/1n/1n H in OUT/VDDH/GND leads, 1.0 nF.

[Record](sw_lim_l1/records/20270102-103904-5672de7.md) · [Measurements](sw_lim_l1/corners/20270102-103904-5672de7/points.json)

[Terminal stress](sw_lim_l1/corners/20270102-103904-5672de7/stress.csv) passes at 45/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Separately, 8072 peaks exceed the PSP103 warning thresholds and the simulator log holds warnings at 1 points.

| Stress row | Status | Worst signed case | Limit | Points failing |
|---|---|---|---|---|
| SOA.1 | ratified | -3.2699 V VGS on `xlsp1` (`ff_27c_3.15v`) | 3.30 V | 0 |
| SOA.2 | proposed | -3.2870 V VGS on `xlsp1` (`ff_125c_3.15v`) | 3.30 V | 0 |
| SOA.3 | proposed | +3.2874 V VGD on `xng4q` (`ff_-40c_3.15v`) | 3.30 V | 0 |
| SOA.4 | proposed | -3.2915 V VDS on `xng4q` (`ff_-40c_3.15v`) | 3.30 V | 0 |
| SOA.5 | proposed | -3.2915 V VDS on `xng4p` (`ff_-40c_3.15v`) | 3.30 V | 0 |
| SOA.6 | proposed | +3.2915 V VBD on `xng4p` (`ff_-40c_3.15v`) | 3.30 V | 0 |
| SOA.7 | proposed | +0.1391 V VBD on `xlsn2` (`ff_125c_3.15v`) | 0.30 V | 0 |
| SOA.9 | proposed | +2.0245 V VGS on `xbbp2` (`fs_-40c_3.15v`) | 3.30 V | 0 |

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `t_pd_r` | TIM.1 | > 0 ns, ≤ 20 ns | 17.212 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `t_pd_f` | TIM.1 | > 0 ns, ≤ 20 ns | 18.833 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `t_rise` | TIM.2 | > 0 ns, ≤ 18 ns | 16.197 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `t_fall` | TIM.3 | > 0 ns, ≤ 18 ns | 14.755 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `v_hi_gap` | TIM.4 | ≥ -0.05 V | -1.4409e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `v_lo` | TIM.4 | ≤ 0.05 V | 9.0314e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `dt_r` | DT.1 | ≥ 0.5 ns, ≤ 5 ns | 0.64057 ns (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `dt_f` | DT.1 | ≥ 0.5 ns, ≤ 5 ns | 0.4924 ns (`ff_-40c_3.15v`) | 44 / 45 | 0 |
| `out_min` | §1 excursion (G1) | ≥ -0.15 V | -0.10312 V (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `out_max_gap` | §1 excursion (G1) | ≤ 0.15 V | 0.087863 V (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `out_max` | §1 excursion (G1) | ≤ 3.3 V | 3.229 V (`ff_-40c_3.15v`) | 45 / 45 | 0 |

## `sw_lim_l2` — Switching, IN 0.3*vddl_val <-> 0.7*vddl_val, 2n/2n/2n H in OUT/VDDH/GND leads, 1.0 nF.

[Record](sw_lim_l2/records/20270102-103903-5672de7.md) · [Measurements](sw_lim_l2/corners/20270102-103903-5672de7/points.json)

[Terminal stress](sw_lim_l2/corners/20270102-103903-5672de7/stress.csv) passes at 45/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Separately, 8134 peaks exceed the PSP103 warning thresholds and the simulator log holds warnings at 1 points.

| Stress row | Status | Worst signed case | Limit | Points failing |
|---|---|---|---|---|
| SOA.1 | ratified | -3.2669 V VGS on `xlsp1` (`ff_27c_3.15v`) | 3.30 V | 0 |
| SOA.2 | proposed | -3.2844 V VGS on `xlsp1` (`ff_125c_3.15v`) | 3.30 V | 0 |
| SOA.3 | proposed | -3.2860 V VGD on `xbbn3` (`ff_125c_3.15v`) | 3.30 V | 0 |
| SOA.4 | proposed | -3.2909 V VDS on `xng4q` (`ff_-40c_3.15v`) | 3.30 V | 0 |
| SOA.5 | proposed | -3.2909 V VDS on `xng4p` (`ff_-40c_3.15v`) | 3.30 V | 0 |
| SOA.6 | proposed | +3.2909 V VBD on `xng4p` (`ff_-40c_3.15v`) | 3.30 V | 0 |
| SOA.7 | proposed | +0.1553 V VBD on `xclm` (`fs_-40c_3.15v`) | 0.30 V | 0 |
| SOA.9 | proposed | +2.0265 V VGS on `xbbp2` (`fs_-40c_3.15v`) | 3.30 V | 0 |

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `t_pd_r` | TIM.1 | > 0 ns, ≤ 20 ns | 17.4 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `t_pd_f` | TIM.1 | > 0 ns, ≤ 20 ns | 19.024 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `t_rise` | TIM.2 | > 0 ns, ≤ 18 ns | 16.517 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `t_fall` | TIM.3 | > 0 ns, ≤ 18 ns | 15.058 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `v_hi_gap` | TIM.4 | ≥ -0.05 V | -1.4409e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `v_lo` | TIM.4 | ≤ 0.05 V | 9.0314e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `dt_r` | DT.1 | ≥ 0.5 ns, ≤ 5 ns | 0.6517 ns (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `dt_f` | DT.1 | ≥ 0.5 ns, ≤ 5 ns | 0.50561 ns (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `out_min` | §1 excursion (G1) | ≥ -0.15 V | -0.15535 V (`fs_-40c_3.15v`) | 44 / 45 | 0 |
| `out_max_gap` | §1 excursion (G1) | ≤ 0.15 V | 0.13498 V (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `out_max` | §1 excursion (G1) | ≤ 3.3 V | 3.2882 V (`ff_-40c_3.15v`) | 45 / 45 | 0 |

## `sw_lim_lg2` — Switching, IN 0.3*vddl_val <-> 0.7*vddl_val, 0/0/2n H in OUT/VDDH/GND leads, 1.0 nF.

[Record](sw_lim_lg2/records/20270102-103908-5672de7.md) · [Measurements](sw_lim_lg2/corners/20270102-103908-5672de7/points.json)

[Terminal stress](sw_lim_lg2/corners/20270102-103908-5672de7/stress.csv) passes at 45/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Separately, 8137 peaks exceed the PSP103 warning thresholds and the simulator log holds warnings at 2 points.

| Stress row | Status | Worst signed case | Limit | Points failing |
|---|---|---|---|---|
| SOA.1 | ratified | -3.2715 V VGS on `xlsp1` (`ff_27c_3.15v`) | 3.30 V | 0 |
| SOA.2 | proposed | -3.2879 V VGS on `xlsp1` (`ff_125c_3.15v`) | 3.30 V | 0 |
| SOA.3 | proposed | -3.2879 V VGB on `xlsp1` (`ff_125c_3.15v`) | 3.30 V | 0 |
| SOA.4 | proposed | -3.2676 V VDS on `xundp` (`ff_-40c_3.15v`) | 3.30 V | 0 |
| SOA.5 | proposed | -3.2879 V VDS on `xlsp2` (`ff_125c_3.15v`) | 3.30 V | 0 |
| SOA.6 | proposed | +3.2879 V VBD on `xlsp2` (`ff_125c_3.15v`) | 3.30 V | 0 |
| SOA.7 | proposed | +0.1391 V VBD on `xlsn2` (`ff_125c_3.15v`) | 0.30 V | 0 |
| SOA.9 | proposed | +2.0141 V VGS on `xbbp2` (`fs_-40c_3.15v`) | 3.30 V | 0 |

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `t_pd_r` | TIM.1 | > 0 ns, ≤ 20 ns | 17.017 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `t_pd_f` | TIM.1 | > 0 ns, ≤ 20 ns | 18.917 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `t_rise` | TIM.2 | > 0 ns, ≤ 18 ns | 16.015 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `t_fall` | TIM.3 | > 0 ns, ≤ 18 ns | 14.563 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `v_hi_gap` | TIM.4 | ≥ -0.05 V | -1.4409e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `v_lo` | TIM.4 | ≤ 0.05 V | 9.0314e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `dt_r` | DT.1 | ≥ 0.5 ns, ≤ 5 ns | 0.64329 ns (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `dt_f` | DT.1 | ≥ 0.5 ns, ≤ 5 ns | 0.505 ns (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `out_min` | §1 excursion (G1) | ≥ -0.15 V | -0.10695 V (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `out_max_gap` | §1 excursion (G1) | ≤ 0.15 V | 0.0060657 V (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `out_max` | §1 excursion (G1) | ≤ 3.3 V | 3.1682 V (`ff_-40c_3.15v`) | 45 / 45 | 0 |

## `sw_lim_lh2` — Switching, IN 0.3*vddl_val <-> 0.7*vddl_val, 0/2n/0 H in OUT/VDDH/GND leads, 1.0 nF.

[Record](sw_lim_lh2/records/20270102-103907-5672de7.md) · [Measurements](sw_lim_lh2/corners/20270102-103907-5672de7/points.json)

[Terminal stress](sw_lim_lh2/corners/20270102-103907-5672de7/stress.csv) passes at 44/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Separately, 8122 peaks exceed the PSP103 warning thresholds and the simulator log holds warnings at 1 points.

| Stress row | Status | Worst signed case | Limit | Points failing |
|---|---|---|---|---|
| SOA.1 | ratified | -3.2681 V VGS on `xlsp1` (`ff_27c_3.15v`) | 3.30 V | 0 |
| SOA.2 | proposed | -3.2854 V VGS on `xlsp1` (`ff_125c_3.15v`) | 3.30 V | 0 |
| SOA.3 | proposed | +3.2979 V VGD on `xng4q` (`ff_-40c_3.15v`) | 3.30 V | 0 |
| SOA.4 | proposed | -3.2785 V VDS on `xng4q` (`sf_-40c_3.15v`) | 3.30 V | 0 |
| SOA.5 | proposed | -3.3101 V VDS on `xng4p` (`ff_-40c_3.15v`) | 3.30 V | 1 |
| SOA.6 | proposed | +3.3101 V VBD on `xng4p` (`ff_-40c_3.15v`) | 3.30 V | 1 |
| SOA.7 | proposed | +0.1400 V VBD on `xlsn2` (`ff_125c_3.15v`) | 0.30 V | 0 |
| SOA.9 | proposed | +2.0203 V VGS on `xbbp2` (`fs_-40c_3.15v`) | 3.30 V | 0 |

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `t_pd_r` | TIM.1 | > 0 ns, ≤ 20 ns | 17.299 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `t_pd_f` | TIM.1 | > 0 ns, ≤ 20 ns | 18.619 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `t_rise` | TIM.2 | > 0 ns, ≤ 18 ns | 16.017 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `t_fall` | TIM.3 | > 0 ns, ≤ 18 ns | 14.537 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `v_hi_gap` | TIM.4 | ≥ -0.05 V | -1.4409e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `v_lo` | TIM.4 | ≤ 0.05 V | 9.0314e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `dt_r` | DT.1 | ≥ 0.5 ns, ≤ 5 ns | 0.64438 ns (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `dt_f` | DT.1 | ≥ 0.5 ns, ≤ 5 ns | 0.50248 ns (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `out_min` | §1 excursion (G1) | ≥ -0.15 V | -0.003934 V (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `out_max_gap` | §1 excursion (G1) | ≤ 0.15 V | 0.030471 V (`sf_-40c_3.00v`) | 45 / 45 | 0 |
| `out_max` | §1 excursion (G1) | ≤ 3.3 V | 3.1547 V (`ss_125c_3.15v`) | 45 / 45 | 0 |

## `sw_lim_lo2` — Switching, IN 0.3*vddl_val <-> 0.7*vddl_val, 2n/0/0 H in OUT/VDDH/GND leads, 1.0 nF.

[Record](sw_lim_lo2/records/20270102-103905-5672de7.md) · [Measurements](sw_lim_lo2/corners/20270102-103905-5672de7/points.json)

[Terminal stress](sw_lim_lo2/corners/20270102-103905-5672de7/stress.csv) passes at 45/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Separately, 7890 peaks exceed the PSP103 warning thresholds and the simulator log holds warnings at 1 points.

| Stress row | Status | Worst signed case | Limit | Points failing |
|---|---|---|---|---|
| SOA.1 | ratified | -3.2734 V VGS on `xlsp1` (`ff_27c_3.15v`) | 3.30 V | 0 |
| SOA.2 | proposed | -3.2897 V VGS on `xlsp1` (`ff_125c_3.15v`) | 3.30 V | 0 |
| SOA.3 | proposed | -3.2897 V VGB on `xlsp1` (`ff_125c_3.15v`) | 3.30 V | 0 |
| SOA.4 | proposed | -3.2886 V VDS on `xng4q` (`ff_-40c_3.15v`) | 3.30 V | 0 |
| SOA.5 | proposed | -3.2897 V VDS on `xlsp2` (`ff_125c_3.15v`) | 3.30 V | 0 |
| SOA.6 | proposed | +3.2897 V VBD on `xlsp2` (`ff_125c_3.15v`) | 3.30 V | 0 |
| SOA.7 | proposed | +0.1397 V VBD on `xlsn2` (`ff_125c_3.15v`) | 0.30 V | 0 |
| SOA.9 | proposed | +2.0170 V VGS on `xbbp2` (`fs_-40c_3.15v`) | 3.30 V | 0 |

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `t_pd_r` | TIM.1 | > 0 ns, ≤ 20 ns | 17.118 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `t_pd_f` | TIM.1 | > 0 ns, ≤ 20 ns | 18.749 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `t_rise` | TIM.2 | > 0 ns, ≤ 18 ns | 16.437 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `t_fall` | TIM.3 | > 0 ns, ≤ 18 ns | 14.987 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `v_hi_gap` | TIM.4 | ≥ -0.05 V | -1.4409e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `v_lo` | TIM.4 | ≤ 0.05 V | 9.0314e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |
| `dt_r` | DT.1 | ≥ 0.5 ns, ≤ 5 ns | 0.62962 ns (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `dt_f` | DT.1 | ≥ 0.5 ns, ≤ 5 ns | 0.503 ns (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `out_min` | §1 excursion (G1) | ≥ -0.15 V | -0.075314 V (`sf_-40c_3.15v`) | 45 / 45 | 0 |
| `out_max_gap` | §1 excursion (G1) | ≤ 0.15 V | 0.11314 V (`ff_-40c_3.15v`) | 45 / 45 | 0 |
| `out_max` | §1 excursion (G1) | ≤ 3.3 V | 3.263 V (`ff_-40c_3.15v`) | 45 / 45 | 0 |

## `uvh_hi` — VDDH UVLO threshold ramp at 1 V/ms, IN = VDDL (sustained high), 1.0 nF load.

[Record](uvh_hi/records/20270102-101936-3fc176c.md) · [Measurements](uvh_hi/corners/20270102-101936-3fc176c/points.json)

[Terminal stress](uvh_hi/corners/20270102-101936-3fc176c/stress.csv) passes at 39/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Separately, 3858 peaks exceed the PSP103 warning thresholds and the simulator log holds warnings at 0 points.

| Stress row | Status | Worst signed case | Limit | Points failing |
|---|---|---|---|---|
| SOA.1 | ratified | +3.1500 V VGS on `xng2n` (`fs_27c_3.15v`) | 3.30 V | 0 |
| SOA.2 | proposed | +3.1500 V VGS on `xng2n` (`ss_-40c_3.15v`) | 3.30 V | 0 |
| SOA.3 | proposed | -3.1500 V VGD on `xopm` (`ss_27c_3.15v`) | 3.30 V | 0 |
| SOA.4 | proposed | -3.1572 V VDS on `xbbp4` (`fs_27c_3.15v`) | 3.30 V | 0 |
| SOA.5 | proposed | -3.3198 V VDS on `xbbp4` (`ss_-40c_3.15v`) | 3.30 V | 1 |
| SOA.6 | proposed | -3.1500 V VBD on `xng3n` (`tt_27c_3.15v`) | 3.30 V | 0 |
| SOA.7 | proposed | -0.3190 V VBD on `xbbp2` (`ss_-40c_2.85v`) | 0.30 V | 6 |
| SOA.9 | proposed | -0.0156 V VGS on `xiin2` (`sf_-40c_2.85v`) | 1.65 V | 0 |

OUT release (`v_hr`) falls in the proposed band at 27/45 points. Detector trip (`v_det_r`, diagnostic) spans 2.2354–2.6577 V and falls in that band at 27/45. An in-band release masks a low detector trip at 0 points. The widest interval across an event is 291.1 ps. [Solver comparison](ramp-convergence.md).

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `v_hr` | UVL.1 | ≥ 2.4 V, ≤ 2.7 V | 2.2354 V (`ff_125c_2.85v`) | 27 / 45 | 0 |
| `v_hf` | UVL.2 | ≥ 2.2 V, ≤ 2.55 V | 2.0213 V (`ff_125c_3.00v`) | 27 / 45 | 0 |
| `hyst` | UVL.3 | ≥ 0.12 V, ≤ 0.35 V | 0.13233 V (`ff_-40c_2.85v`) | 45 / 45 | 0 |
| `t_compl` | UVL.1 | ≤ 10000 ns | 7.2195 ns (`fs_125c_2.85v`) | 45 / 45 | 0 |
| `compl_min` | UVL.1 | ≥ 0 V | 0.00017691 V (`tt_125c_2.85v`) | 45 / 45 | 0 |
| `vout_pre` | UVL.8 | ≤ 0.2 V | 0.19993 V (`fs_125c_2.85v`) | 45 / 45 | 0 |
| `vout_post` | UVL.8 | ≤ 0.2 V | 0.01494 V (`ff_125c_3.00v`) | 45 / 45 | 0 |

## `uvh_lo` — VDDH UVLO threshold ramp at 1 V/ms, IN = 0.7 VDDL (logic-limit high), 1.0 nF load.

[Record](uvh_lo/records/20270102-101947-3fc176c.md) · [Measurements](uvh_lo/corners/20270102-101947-3fc176c/points.json)

[Terminal stress](uvh_lo/corners/20270102-101947-3fc176c/stress.csv) passes at 39/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Separately, 3865 peaks exceed the PSP103 warning thresholds and the simulator log holds warnings at 0 points.

| Stress row | Status | Worst signed case | Limit | Points failing |
|---|---|---|---|---|
| SOA.1 | ratified | +3.1500 V VGS on `xcde` (`tt_27c_3.15v`) | 3.30 V | 0 |
| SOA.2 | proposed | +3.1500 V VGS on `xcde` (`fs_-40c_3.15v`) | 3.30 V | 0 |
| SOA.3 | proposed | -3.1500 V VGD on `xopm` (`ss_27c_3.15v`) | 3.30 V | 0 |
| SOA.4 | proposed | -3.1572 V VDS on `xbbp4` (`fs_27c_3.15v`) | 3.30 V | 0 |
| SOA.5 | proposed | -3.3198 V VDS on `xbbp4` (`ss_-40c_3.15v`) | 3.30 V | 1 |
| SOA.6 | proposed | -3.1500 V VBD on `xng3n` (`fs_-40c_3.15v`) | 3.30 V | 0 |
| SOA.7 | proposed | -0.3190 V VBD on `xbbp2` (`ss_-40c_2.85v`) | 0.30 V | 6 |
| SOA.9 | proposed | -0.0422 V VGS on `xiin2` (`ss_-40c_2.85v`) | 1.65 V | 0 |

OUT release (`v_hr`) falls in the proposed band at 27/45 points. Detector trip (`v_det_r`, diagnostic) spans 2.2354–2.6577 V and falls in that band at 27/45. An in-band release masks a low detector trip at 0 points. The widest interval across an event is 312 ps. [Solver comparison](ramp-convergence.md).

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `v_hr` | UVL.1 | ≥ 2.4 V, ≤ 2.7 V | 2.2354 V (`ff_125c_2.85v`) | 27 / 45 | 0 |
| `v_hf` | UVL.2 | ≥ 2.2 V, ≤ 2.55 V | 2.0213 V (`ff_125c_2.85v`) | 27 / 45 | 0 |
| `hyst` | UVL.3 | ≥ 0.12 V, ≤ 0.35 V | 0.13233 V (`ff_-40c_2.85v`) | 45 / 45 | 0 |
| `t_compl` | UVL.1 | ≤ 10000 ns | 7.2785 ns (`fs_125c_3.00v`) | 45 / 45 | 0 |
| `compl_min` | UVL.1 | ≥ 0 V | 2.7348e-05 V (`ss_-40c_3.15v`) | 45 / 45 | 0 |
| `vout_pre` | UVL.8 | ≤ 0.2 V | 0.19998 V (`ff_27c_3.15v`) | 45 / 45 | 0 |
| `vout_post` | UVL.8 | ≤ 0.2 V | 0.01494 V (`ff_125c_3.00v`) | 45 / 45 | 0 |

## `uvl_07` — VDDL UVLO threshold ramp at 1 V/ms, IN = 0.7 VDDL(t), 1.0 nF load. Level shifter starts low.

[Record](uvl_07/records/20270102-102007-3fc176c.md) · [Measurements](uvl_07/corners/20270102-102007-3fc176c/points.json)

[Terminal stress](uvl_07/corners/20270102-102007-3fc176c/stress.csv) passes at 45/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Separately, 8691 peaks exceed the PSP103 warning thresholds and the simulator log holds warnings at 1 points.

| Stress row | Status | Worst signed case | Limit | Points failing |
|---|---|---|---|---|
| SOA.1 | ratified | -3.2226 V VGS on `xng4p` (`fs_27c_3.15v`) | 3.30 V | 0 |
| SOA.2 | proposed | -3.2228 V VGS on `xng4p` (`fs_-40c_3.15v`) | 3.30 V | 0 |
| SOA.3 | proposed | +3.2733 V VGB on `xpg3n` (`ss_-40c_3.15v`) | 3.30 V | 0 |
| SOA.4 | proposed | +3.2354 V VDS on `xpg2n` (`ss_125c_3.15v`) | 3.30 V | 0 |
| SOA.5 | proposed | +3.2733 V VDS on `xpg2n` (`ss_-40c_3.15v`) | 3.30 V | 0 |
| SOA.6 | proposed | -3.2733 V VBD on `xpg2n` (`ss_-40c_3.15v`) | 3.30 V | 0 |
| SOA.7 | proposed | -0.1288 V VBD on `xng4p` (`ff_-40c_3.15v`) | 0.30 V | 0 |
| SOA.9 | proposed | -0.1160 V VGS on `xiin2` (`ss_-40c_3.15v`) | 1.65 V | 0 |

OUT release (`v_hr`) falls in the proposed band at 41/45 points. Detector trip (`v_det_r`, diagnostic) spans 0.87784–1.022 V and falls in that band at 41/45. An in-band release masks a low detector trip at 0 points. The widest interval across an event is 123.8 ps. [Solver comparison](ramp-convergence.md).

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `v_hr` | UVL.4 | ≥ 0.85 V, ≤ 1 V | 1.022 V (`ss_-40c_3.15v`) | 41 / 45 | 0 |
| `v_hf` | UVL.5 | ≥ 0.7 V, ≤ 0.88 V | 0.89698 V (`ss_-40c_3.15v`) | 42 / 45 | 0 |
| `hyst` | UVL.6 | ≥ 0.12 V, ≤ 0.25 V | 0.11456 V (`fs_-40c_2.85v`) | 39 / 45 | 0 |
| `t_compl` | UVL.4 | ≤ 10000 ns | 6.4203 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `compl_min` | UVL.4 | ≥ 0 V | 0.00024157 V (`ff_27c_3.00v`) | 45 / 45 | 0 |
| `vout_pre` | UVL.8 | ≤ 0.2 V | 0.19984 V (`ss_27c_2.85v`) | 45 / 45 | 0 |
| `vout_post` | UVL.8 | ≤ 0.2 V | 7.3854e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |

## `uvl_07_on` — VDDL UVLO threshold ramp at 1 V/ms, IN = 0.7 VDDL(t), 1.0 nF load. Level shifter starts high.

[Record](uvl_07_on/records/20270102-102025-3fc176c.md) · [Measurements](uvl_07_on/corners/20270102-102025-3fc176c/points.json)

[Terminal stress](uvl_07_on/corners/20270102-102025-3fc176c/stress.csv) passes at 39/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Separately, 8797 peaks exceed the PSP103 warning thresholds and the simulator log holds warnings at 0 points.

| Stress row | Status | Worst signed case | Limit | Points failing |
|---|---|---|---|---|
| SOA.1 | ratified | -3.2226 V VGS on `xng4p` (`fs_27c_3.15v`) | 3.30 V | 0 |
| SOA.2 | proposed | -3.2228 V VGS on `xng4p` (`fs_-40c_3.15v`) | 3.30 V | 0 |
| SOA.3 | proposed | +3.2733 V VGB on `xpg3n` (`ss_-40c_3.15v`) | 3.30 V | 0 |
| SOA.4 | proposed | +3.2354 V VDS on `xpg2n` (`ss_125c_3.15v`) | 3.30 V | 0 |
| SOA.5 | proposed | +3.2733 V VDS on `xpg2n` (`ss_-40c_3.15v`) | 3.30 V | 0 |
| SOA.6 | proposed | -3.2733 V VBD on `xpg2n` (`ss_-40c_3.15v`) | 3.30 V | 0 |
| SOA.7 | proposed | +0.3418 V VBD on `xiin1` (`ss_-40c_3.15v`) | 0.30 V | 6 |
| SOA.9 | proposed | -0.3418 V VGS on `xiin2` (`ss_-40c_3.15v`) | 1.65 V | 0 |

OUT release (`v_hr`) falls in the proposed band at 41/45 points. Detector trip (`v_det_r`, diagnostic) spans 0.87784–1.022 V and falls in that band at 41/45. An in-band release masks a low detector trip at 0 points. The widest interval across an event is 115.8 ps. [Solver comparison](ramp-convergence.md).

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `v_hr` | UVL.4 | ≥ 0.85 V, ≤ 1 V | 1.022 V (`ss_-40c_3.15v`) | 41 / 45 | 0 |
| `v_hf` | UVL.5 | ≥ 0.7 V, ≤ 0.88 V | 0.89698 V (`ss_-40c_3.15v`) | 42 / 45 | 0 |
| `hyst` | UVL.6 | ≥ 0.12 V, ≤ 0.25 V | 0.11456 V (`fs_-40c_2.85v`) | 39 / 45 | 0 |
| `t_compl` | UVL.4 | ≤ 10000 ns | 6.4128 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `compl_min` | UVL.4 | ≥ 0 V | 0.00015019 V (`fs_125c_2.85v`) | 45 / 45 | 0 |
| `vout_pre` | UVL.8 | ≤ 0.2 V | 0.19969 V (`sf_125c_2.85v`) | 45 / 45 | 0 |
| `vout_post` | UVL.8 | ≤ 0.2 V | 7.3854e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |

## `uvl_track` — VDDL UVLO threshold ramp at 1 V/ms, IN = VDDL(t), 1.0 nF load. Level shifter starts low.

[Record](uvl_track/records/20270102-101957-3fc176c.md) · [Measurements](uvl_track/corners/20270102-101957-3fc176c/points.json)

[Terminal stress](uvl_track/corners/20270102-101957-3fc176c/stress.csv) passes at 45/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Separately, 8676 peaks exceed the PSP103 warning thresholds and the simulator log holds warnings at 1 points.

| Stress row | Status | Worst signed case | Limit | Points failing |
|---|---|---|---|---|
| SOA.1 | ratified | -3.2226 V VGS on `xng4p` (`fs_27c_3.15v`) | 3.30 V | 0 |
| SOA.2 | proposed | -3.2228 V VGS on `xng4p` (`fs_-40c_3.15v`) | 3.30 V | 0 |
| SOA.3 | proposed | +3.2733 V VGB on `xpg3n` (`ss_-40c_3.15v`) | 3.30 V | 0 |
| SOA.4 | proposed | +3.2354 V VDS on `xpg2n` (`ss_125c_3.15v`) | 3.30 V | 0 |
| SOA.5 | proposed | +3.2733 V VDS on `xpg2n` (`ss_-40c_3.15v`) | 3.30 V | 0 |
| SOA.6 | proposed | -3.2733 V VBD on `xpg2n` (`ss_-40c_3.15v`) | 3.30 V | 0 |
| SOA.7 | proposed | -0.1288 V VBD on `xng4p` (`ff_-40c_3.15v`) | 0.30 V | 0 |
| SOA.9 | proposed | -0.0582 V VGS on `xiin2` (`ss_-40c_2.85v`) | 1.65 V | 0 |

OUT release (`v_hr`) falls in the proposed band at 41/45 points. Detector trip (`v_det_r`, diagnostic) spans 0.87784–1.022 V and falls in that band at 41/45. An in-band release masks a low detector trip at 0 points. The widest interval across an event is 116.2 ps. [Solver comparison](ramp-convergence.md).

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `v_hr` | UVL.4 | ≥ 0.85 V, ≤ 1 V | 1.022 V (`ss_-40c_3.15v`) | 41 / 45 | 0 |
| `v_hf` | UVL.5 | ≥ 0.7 V, ≤ 0.88 V | 0.89698 V (`ss_-40c_3.15v`) | 42 / 45 | 0 |
| `hyst` | UVL.6 | ≥ 0.12 V, ≤ 0.25 V | 0.11456 V (`fs_-40c_2.85v`) | 39 / 45 | 0 |
| `t_compl` | UVL.4 | ≤ 10000 ns | 6.4543 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `compl_min` | UVL.4 | ≥ 0 V | 0.00097584 V (`tt_125c_2.85v`) | 45 / 45 | 0 |
| `vout_pre` | UVL.8 | ≤ 0.2 V | 0.19972 V (`ss_-40c_2.85v`) | 45 / 45 | 0 |
| `vout_post` | UVL.8 | ≤ 0.2 V | 7.3854e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |

## `uvl_track_on` — VDDL UVLO threshold ramp at 1 V/ms, IN = VDDL(t), 1.0 nF load. Level shifter starts high.

[Record](uvl_track_on/records/20270102-102017-3fc176c.md) · [Measurements](uvl_track_on/corners/20270102-102017-3fc176c/points.json)

[Terminal stress](uvl_track_on/corners/20270102-102017-3fc176c/stress.csv) passes at 39/45 points. 0 unevaluable. **0 points with observed SOA.1 violations**. Separately, 8782 peaks exceed the PSP103 warning thresholds and the simulator log holds warnings at 0 points.

| Stress row | Status | Worst signed case | Limit | Points failing |
|---|---|---|---|---|
| SOA.1 | ratified | -3.2226 V VGS on `xng4p` (`fs_27c_3.15v`) | 3.30 V | 0 |
| SOA.2 | proposed | -3.2228 V VGS on `xng4p` (`fs_-40c_3.15v`) | 3.30 V | 0 |
| SOA.3 | proposed | +3.2733 V VGB on `xpg3n` (`ss_-40c_3.15v`) | 3.30 V | 0 |
| SOA.4 | proposed | +3.2354 V VDS on `xpg2n` (`ss_125c_3.15v`) | 3.30 V | 0 |
| SOA.5 | proposed | +3.2733 V VDS on `xpg2n` (`ss_-40c_3.15v`) | 3.30 V | 0 |
| SOA.6 | proposed | -3.2733 V VBD on `xpg2n` (`ss_-40c_3.15v`) | 3.30 V | 0 |
| SOA.7 | proposed | +0.3416 V VBD on `xiin1` (`ss_-40c_3.15v`) | 0.30 V | 6 |
| SOA.9 | proposed | -0.3416 V VGS on `xiin2` (`ss_-40c_3.15v`) | 1.65 V | 0 |

OUT release (`v_hr`) falls in the proposed band at 41/45 points. Detector trip (`v_det_r`, diagnostic) spans 0.87784–1.022 V and falls in that band at 41/45. An in-band release masks a low detector trip at 0 points. The widest interval across an event is 113.6 ps. [Solver comparison](ramp-convergence.md).

| Measurement | Proposed row | Limit | Worst measured (point) | Pass / graded | Invalid |
|---|---|---|---|---|---|
| `v_hr` | UVL.4 | ≥ 0.85 V, ≤ 1 V | 1.022 V (`ss_-40c_3.15v`) | 41 / 45 | 0 |
| `v_hf` | UVL.5 | ≥ 0.7 V, ≤ 0.88 V | 0.89698 V (`ss_-40c_3.15v`) | 42 / 45 | 0 |
| `hyst` | UVL.6 | ≥ 0.12 V, ≤ 0.25 V | 0.11456 V (`fs_-40c_2.85v`) | 39 / 45 | 0 |
| `t_compl` | UVL.4 | ≤ 10000 ns | 6.433 ns (`ss_125c_2.85v`) | 45 / 45 | 0 |
| `compl_min` | UVL.4 | ≥ 0 V | 0.00033729 V (`sf_-40c_3.15v`) | 45 / 45 | 0 |
| `vout_pre` | UVL.8 | ≤ 0.2 V | 0.19994 V (`sf_27c_3.00v`) | 45 / 45 | 0 |
| `vout_post` | UVL.8 | ≤ 0.2 V | 7.3854e-07 V (`ff_125c_3.15v`) | 45 / 45 | 0 |
