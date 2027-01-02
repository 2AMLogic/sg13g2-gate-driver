# Switching and absent-rail convergence

At all 43 selected points the completed runs agree on the compared functional grades. The two marginal stress checks are shown separately below. Of 151 [solver cases](current-convergence.csv), 145 completed. A step failure means ngspice could not advance. Terminated runs stopped externally. Neither contributes partial readings. Each range includes P45, both methods and at least one finer run.

P45 uses Gear with reltol 1e-4 and a maximum step of 100 ps for switching and 1 ns for absent rails. Both Gear and trapezoidal integration repeat the 0 nH runs at 75 ps with trtol 3. The 2 nH comparisons use chgtol 1e-14, undamped trapezoidal integration at 100 ps and Gear at 75 ps with reltol 5e-5. Full swing also includes trapezoidal runs at 75 ps with reltol 5e-5. The absent-rail runs use both methods at 1 ns and 500 ps, with trtol 3 at 500 ps. The 0 nH and absent-rail benches use chgtol 1e-18 and damp the trapezoidal current error with xmu 0.49.

The CSV gives SI values and signed extrema. Quiet current is the largest absolute sample 100–400 ns after either crossing. ST uses the full half-cycle. The absent-rail means average magnitudes in the original measurement windows.

## 0 nH

| Bench | Point | Complete | Rising DT (ps) | Falling DT (ps) | Larger charge (pC) | Larger peak (mA) | Quiet current (nA) |
|---|---|---|---|---|---|---|---|
| `sw_full_l0` | `ff_-40c_3.15v` | 3/3 | 680.8656 to 681.0227 | 508.8647 to 508.8963 | 0.1604225 to 0.1605403 | 0.9934038 to 0.9944554 | 0.000541 |
| `sw_full_l0` | `sf_-40c_3.15v` | 3/3 | 809.1089 to 809.494 | 610.7023 to 610.9183 | 0.1511178 to 0.1512258 | 0.873865 to 0.8747422 | 0.0002237 |
| `sw_full_l0` | `ff_125c_3.15v` | 3/3 | 1185.32 to 1185.84 | 943.0237 to 943.3013 | 0.2030816 to 0.2033193 | 0.616049 to 0.6168908 | 157.9 |
| `sw_full_l0` | `ss_-40c_3.15v` | 3/3 | 1028.072 to 1028.526 | 798.8178 to 799.3159 | 0.1443155 to 0.1444464 | 0.7539228 to 0.7550422 | 2.02e-05 |
| `sw_full_l0` | `ss_125c_2.85v` | 3/3 | 1903.493 to 1904.118 | 1567.179 to 1567.942 | 0.1155712 to 0.1156942 | 0.4298439 to 0.4303335 | 22.16 |
| `sw_lim_l0` | `ff_-40c_3.15v` | 3/3 | 680.876 to 681.06 | 508.8558 to 508.9156 | 0.1604173 to 0.160542 | 0.993274 to 0.9944452 | 0.0005409 |
| `sw_lim_l0` | `sf_-40c_3.15v` | 3/3 | 809.1623 to 809.4819 | 610.7028 to 610.9153 | 0.1511177 to 0.1512269 | 0.874279 to 0.8751435 | 0.0002237 |
| `sw_lim_l0` | `ff_125c_3.15v` | 3/3 | 1185.287 to 1185.732 | 943.1321 to 943.5103 | 0.2030511 to 0.2032665 | 0.6153348 to 0.6168615 | 157.9 |
| `sw_lim_l0` | `ss_-40c_3.15v` | 3/3 | 1027.951 to 1028.33 | 798.823 to 799.3194 | 0.1443171 to 0.1444464 | 0.7542715 to 0.7553338 | 2.032e-05 |
| `sw_lim_l0` | `ss_125c_2.85v` | 3/3 | 1903.429 to 1904.088 | 1567.216 to 1567.944 | 0.1155491 to 0.1156743 | 0.4292916 to 0.4303392 | 22.16 |

## 2 nH

| Bench | Point | Complete | OUT minimum (V) | OUT maximum (V) | ≤ 3.30 V |
|---|---|---|---|---|---|
| `sw_full_l2` | `fs_125c_3.15v` | 3/4 | -0.1903563 to -0.1901821 | 3.29812 to 3.298661 | pass |
| `sw_full_l2` | `ff_-40c_3.15v` | 4/4 | -0.5040898 to -0.5024173 | 3.491513 to 3.493005 | fail |
| `sw_full_l2` | `ss_-40c_3.15v` | 3/4 | -0.3627231 to -0.3599052 | 3.339651 to 3.34069 | fail |
| `sw_full_l2` | `ff_125c_3.15v` | 3/4 | -0.2266894 to -0.2255201 | 3.316177 to 3.31701 | fail |
| `sw_full_l2` | `fs_-40c_3.15v` | 3/4 | -0.3763367 to -0.3734666 | 3.221818 to 3.222157 | pass |
| `sw_full_l2` | `fs_27c_3.15v` | 3/4 | -0.2986752 to -0.2975402 | 3.331051 to 3.332204 | fail |
| `sw_full_l2` | `ff_-40c_3.00v` | 4/4 | -0.4520737 to -0.4502373 | 3.284412 to 3.285124 | pass |
| `sw_full_l2` | `ss_125c_3.15v` | 4/4 | -0.176851 to -0.1766938 | 3.295235 to 3.295849 | pass |
| `sw_full_l2` | `sf_27c_3.15v` | 4/4 | -0.3072074 to -0.306242 | 3.309884 to 3.312891 | fail |
| `sw_full_l2` | `ss_125c_2.85v` | 4/4 | -0.1493844 to -0.1491288 | 2.978788 to 2.979171 | pass |
| `sw_full_l2` | `ss_-40c_3.00v` | 3/4 | -0.3409744 to -0.3367733 | 3.180915 to 3.181339 | pass |
| `sw_lim_l2` | `fs_125c_3.15v` | 3/3 | -0.1903588 to -0.1900298 | 3.297932 to 3.298637 | pass |
| `sw_lim_l2` | `ff_-40c_3.15v` | 3/3 | -0.5039508 to -0.5023321 | 3.490333 to 3.492463 | fail |
| `sw_lim_l2` | `ss_-40c_3.15v` | 3/3 | -0.3624266 to -0.3597927 | 3.339484 to 3.340883 | fail |
| `sw_lim_l2` | `ff_125c_3.15v` | 3/3 | -0.2266499 to -0.2251782 | 3.315828 to 3.316391 | fail |
| `sw_lim_l2` | `fs_-40c_3.15v` | 3/3 | -0.3762341 to -0.3733955 | 3.221856 to 3.222071 | pass |
| `sw_lim_l2` | `fs_27c_3.15v` | 3/3 | -0.2978829 to -0.2974749 | 3.331156 to 3.332186 | fail |
| `sw_lim_l2` | `ff_-40c_3.00v` | 3/3 | -0.4520808 to -0.4501709 | 3.283576 to 3.285046 | pass |
| `sw_lim_l2` | `ss_125c_3.15v` | 3/3 | -0.177072 to -0.1767526 | 3.295207 to 3.295834 | pass |
| `sw_lim_l2` | `sf_27c_3.15v` | 3/3 | -0.3075066 to -0.3060906 | 3.309434 to 3.311844 | fail |
| `sw_lim_l2` | `ss_125c_2.85v` | 3/3 | -0.1493702 to -0.1491729 | 2.978783 to 2.978906 | pass |
| `sw_lim_l2` | `ss_-40c_3.00v` | 3/3 | -0.3405521 to -0.3366735 | 3.181045 to 3.181542 | pass |

### Marginal terminal stress at −40 °C

The range covers every completed setting at the indicated point. A range crossing the proposed limit leaves that individual grade unresolved. The P45 stress tables retain the single-run readings.

| Bench | Point | Terminal | Magnitude (V) | Proposed limit | Result |
|---|---|---|---|---|---|
| `sw_full_l2` | `ff_-40c_3.15v` | `xul1n_vds` | 1.6520222 to 1.6522298 | SOA.5 ≤ 1.65 V | fail |
| `sw_full_l2` | `ss_-40c_3.00v` | `xopm_vgd` | 3.3000327 to 3.3025678 | SOA.3 ≤ 3.30 V | fail |
| `sw_lim_l2` | `ff_-40c_3.15v` | `xul1n_vds` | 1.6510644 to 1.6511455 | SOA.5 ≤ 1.65 V | fail |
| `sw_lim_l2` | `ss_-40c_3.00v` | `xopm_vgd` | 3.3000307 to 3.3020384 | SOA.3 ≤ 3.30 V | fail |

## Absent rails

| Bench | Point | Complete | Largest graded peak (µA) | Larger IN mean (nA) | Absent mean (nA) |
|---|---|---|---|---|---|
| `seq_vddh_absent_toggle` | `fs_27c_2.85v` | 4/4 | 30.11303 to 30.15331 | 0.03898607 to 0.03898639 | 0.0003705557 to 0.001680722 |
| `seq_vddh_absent_toggle` | `ff_-40c_3.15v` | 4/4 | 42.38253 to 42.49167 | 0.1868219 to 0.1868231 | 2.315136e-05 to 2.387151e-05 |
| `seq_vddh_absent_toggle` | `ff_125c_3.15v` | 4/4 | 40.03877 to 40.08909 | 1.126702 to 1.128958 | 0.3323882 to 0.333487 |
| `seq_vddl_absent_hi` | `ff_125c_2.85v` | 4/4 | 0.02445037 to 0.02447166 | 0.01686709 to 0.01686709 | 0.01590028 to 0.01590028 |
| `seq_vddl_absent_hi` | `sf_-40c_2.85v` | 4/4 | 0.022113 to 0.02295931 | 0.0004890208 to 0.0004890214 | 0.1735934 to 0.1736444 |
| `seq_vddl_absent_hi` | `ss_27c_3.15v` | 4/4 | 0.01587221 to 0.01591664 | 0.000497748 to 0.0004977493 | 0.219023 to 0.2191254 |
| `seq_vddl_absent_toggle` | `ff_125c_2.85v` | 4/4 | 1.382173 to 1.401557 | 1.110363 to 1.112633 | 0.379865 to 0.3803616 |
| `seq_vddl_absent_toggle` | `ff_-40c_3.15v` | 4/4 | 1.332367 to 1.359547 | 0.003794524 to 0.005565169 | 0.2941782 to 0.2942521 |
| `seq_vddl_absent_toggle` | `ss_125c_2.85v` | 4/4 | 1.438526 to 1.454781 | 0.04164989 to 0.04165042 | 0.1177374 to 0.1177724 |
| `seq_vddl_absent_toggle` | `ff_125c_3.15v` | 4/4 | 1.379037 to 1.401492 | 1.110393 to 1.112646 | 0.379742 to 0.3802412 |
| `seq_vddl_absent_toggle` | `ss_125c_3.00v` | 4/4 | 1.438671 to 1.45948 | 0.04162255 to 0.04162299 | 0.1342142 to 0.1342552 |
