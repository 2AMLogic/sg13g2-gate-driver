# Power-sequence, step and hold convergence

Runs agree on every functional and stress grade at 18 of the 20 compared points. Of 60 [solver cases](sequence-convergence.csv), 60 completed.

The P45 deck uses Gear. `trap` repeats it with trapezoidal integration. `gear-fine` halves the step ceiling and reltol, and lowers trtol from 1 to 0.3 at 1 V/ms and from 7 to 2 elsewhere. Peaks are the largest HV magnitudes in each stress row. SOA.1 (ratified) applies at 27 °C and SOA.2 elsewhere. Ranges cover the completed runs.

| Bench | Point | Completed | `t_assert` (ns) | SOA.1 or SOA.2 (V) | SOA.5 (V) | SOA.7 (V) | Grades differ |
|---|---|---|---|---|---|---|---|
| `pwr_lfirst_us_tog` | `ff_27c_3.15v` | gear, trap, gear-fine | 0.00 to 0.00 | SOA.1: 3.28465 to 3.28604 | 3.46233 to 3.46418 | 0.32690 to 0.32690 | no |
| `pwr_lfirst_us_tog` | `ff_125c_3.15v` | gear, trap, gear-fine | 0.00 to 0.00 | SOA.2: 3.30282 to 3.30362 | 3.39811 to 3.39940 | 0.29133 to 0.29395 | no |
| `pwr_lfirst_us_tog` | `sf_-40c_3.15v` | gear, trap, gear-fine | 0.00 to 0.00 | SOA.2: 3.27750 to 3.27940 | 3.50483 to 3.50693 | 0.39043 to 0.39044 | no |
| `pwr_hfirst_us_tog` | `ff_27c_3.15v` | gear, trap, gear-fine | 15.31 to 15.58 | SOA.1: 3.28465 to 3.28610 | 3.28465 to 3.28610 | 0.33373 to 0.33373 | no |
| `pwr_hfirst_us_lo3` | `ss_-40c_3.15v` | gear, trap, gear-fine | 0.00 to 0.00 | SOA.2: 3.15770 to 3.15782 | 3.22098 to 3.22264 | 0.46344 to 0.46344 | no |
| `pwr_hfirst_us_hi7` | `fs_125c_3.15v` | gear, trap, gear-fine | 435.51 to 435.94 | SOA.2: 3.21763 to 3.21872 | 3.21763 to 3.21872 | 0.28663 to 0.28666 | no |
| `pwr_hfirst_us_hi7` | `fs_27c_3.15v` | gear, trap, gear-fine | 407.71 to 408.26 | SOA.1: 3.22225 to 3.22293 | 3.28078 to 3.28083 | 0.38451 to 0.38452 | no |
| `pwr_lfirst_ms_lo` | `sf_-40c_3.15v` | gear, trap, gear-fine | 0.00 to 0.00 | SOA.2: 3.16528 to 3.16532 | 3.50626 to 3.50677 | 0.35714 to 0.35766 | no |
| `pwr_lfirst_ms_lo` | `ss_27c_3.15v` | gear, trap, gear-fine | 0.00 to 0.00 | SOA.1: 3.16604 to 3.16607 | 3.47326 to 3.47373 | 0.32537 to 0.32585 | no |
| `pwr_lfirst_ms_hi` | `ss_-40c_2.85v` | gear, trap, gear-fine | 31.92 to 33.00 | SOA.2: 2.88507 to 2.88513 | 3.03638 to 3.03646 | 0.31055 to 0.31055 | no |
| `pwr_lfirst_ms_hi` | `ff_125c_3.15v` | gear, trap, gear-fine | 0.00 to 0.00 | SOA.2: 3.17025 to 3.25829 | 3.21781 to 3.39949 | 0.09730 to 0.33791 | SOA.5, SOA.7 |
| `pwr_hfirst_ms_hi` | `ss_-40c_2.85v` | gear, trap, gear-fine | 6.91 to 8.44 | SOA.2: 2.92317 to 2.92329 | 2.92317 to 2.92329 | 0.31895 to 0.31895 | no |
| `pwr_hfirst_ms_hi` | `fs_27c_3.15v` | gear, trap, gear-fine | 14.34 to 16.14 | SOA.1: 3.22195 to 3.22250 | 3.22195 to 3.22250 | 0.20605 to 0.20606 | no |
| `pwr_both_ms_hi` | `fs_125c_3.15v` | gear, trap, gear-fine | 60786.45 to 61225.61 | SOA.2: 3.15000 to 3.15000 | 3.15000 to 3.15000 | 0.12521 to 0.36161 | SOA.7 |
| `pwr_both_ms_hi` | `ss_-40c_3.15v` | gear, trap, gear-fine | 40092.73 to 40093.92 | SOA.2: 3.15000 to 3.15000 | 3.31977 to 3.31981 | 0.31046 to 0.31046 | no |
| `step_vddh_hi` | `fs_125c_2.85v` | gear, trap, gear-fine | 411.16 to 412.35 | SOA.2: 2.85000 to 2.85000 | 2.90960 to 2.90973 | 0.16031 to 0.16291 | no |
| `step_vddh_hi` | `ss_-40c_3.15v` | gear, trap, gear-fine | 355.91 to 356.17 | SOA.2: 3.15000 to 3.15001 | 3.41142 to 3.41282 | 0.26212 to 0.26359 | no |
| `step_vddl_hi` | `ss_125c_2.85v` | gear, trap, gear-fine | 97.75 to 98.32 | SOA.2: 2.91382 to 2.91555 | 2.95316 to 2.95413 | 0.10316 to 0.10413 | no |
| `hold_5ma` | `ss_125c_2.85v` | gear, trap, gear-fine | — | SOA.2: 2.89574 to 2.89623 | 2.89574 to 2.89623 | 0.16178 to 0.16227 | no |
| `hold_5ma` | `ff_27c_3.15v` | gear, trap, gear-fine | — | SOA.1: 3.19992 to 3.20033 | 3.22624 to 3.22624 | 0.24567 to 0.24691 | no |

## Grades that differ

| Bench | Point | Row | gear (P45) | gear-fine | trap |
|---|---|---|---|---|---|
| `pwr_lfirst_ms_hi` | `ff_125c_3.15v` | SOA.5 | 3.21781 | 3.21813 | 3.39949 |
| `pwr_lfirst_ms_hi` | `ff_125c_3.15v` | SOA.7 | 0.09730 | 0.09751 | 0.33791 |
| `pwr_both_ms_hi` | `fs_125c_3.15v` | SOA.7 | 0.12521 | 0.12540 | 0.36161 |
