# Switching and absent-rail convergence

At all 41 selected points the completed runs agree on the compared grades. Of 224 [solver cases](current-convergence.csv), 208 completed. A step failure means ngspice stopped early. Those cases contribute no values. Each range includes P45, both methods and at least one finer run.

P45 uses Gear with a 1 ns step ceiling and reltol 1e-4. For 0 nH and absent rails, both methods use chgtol 1e-18 and repeat at 500 ps with trtol 3. Trapezoidal integration uses xmu 0.49 to damp the alternating current error. The 2 nH comparisons use plain trapezoidal and Gear integration. The 1 ns and 500 ps runs use chgtol 1e-14, with reltol 5e-5 at 500 ps. At chgtol 1e-13 the extra trapezoidal run uses 400 ps and reltol 1e-4. Both methods also run at 250 ps and reltol 7.5e-5.

The CSV gives SI values and signed extrema. Quiet current is the largest absolute sample 100–400 ns after either crossing. ST uses the full half-cycle. The absent-rail means average magnitudes in the original measurement windows.

## 0 nH

| Bench | Point | Complete | Rising DT (ps) | Falling DT (ps) | Larger charge (pC) | Larger peak (mA) | Quiet current (nA) |
|---|---|---|---|---|---|---|---|
| `sw_full_l0` | `ff_-40c_3.15v` | 4/4 | 680.6493 to 681.2187 | 508.8697 to 508.9011 | 0.1603065 to 0.1605331 | 0.9933092 to 0.9944552 | 0.02494 |
| `sw_full_l0` | `sf_-40c_3.15v` | 4/4 | 809.11 to 809.4853 | 610.6931 to 610.8964 | 0.1510465 to 0.1512327 | 0.8740513 to 0.8749486 | 0.1383 |
| `sw_full_l0` | `ff_125c_3.15v` | 4/4 | 1185.205 to 1185.707 | 942.9716 to 943.3643 | 0.2029454 to 0.203323 | 0.6154929 to 0.6168917 | 158 |
| `sw_full_l0` | `ss_-40c_3.15v` | 4/4 | 1027.565 to 1028.603 | 798.8162 to 799.3185 | 0.1442301 to 0.1444505 | 0.7528411 to 0.7547177 | 0.09713 |
| `sw_full_l0` | `ss_125c_2.85v` | 4/4 | 1903.448 to 1903.931 | 1567.148 to 1567.938 | 0.1155088 to 0.1156905 | 0.4292579 to 0.4303085 | 22.18 |
| `sw_lim_l0` | `ff_-40c_3.15v` | 4/4 | 680.819 to 681.2269 | 508.8905 to 508.9208 | 0.1603087 to 0.1605358 | 0.9932892 to 0.9944111 | 0.1715 |
| `sw_lim_l0` | `sf_-40c_3.15v` | 4/4 | 809.1106 to 809.8178 | 610.7088 to 610.9218 | 0.151041 to 0.1512256 | 0.873651 to 0.8746827 | 0.1134 |
| `sw_lim_l0` | `ff_125c_3.15v` | 4/4 | 1185.273 to 1185.818 | 943.1097 to 943.4679 | 0.2028374 to 0.2032684 | 0.615059 to 0.6167328 | 158 |
| `sw_lim_l0` | `ss_-40c_3.15v` | 4/4 | 1028.07 to 1028.511 | 798.832 to 799.3174 | 0.1442249 to 0.144448 | 0.7537343 to 0.7548958 | 0.2873 |
| `sw_lim_l0` | `ss_125c_2.85v` | 4/4 | 1903.524 to 1903.954 | 1567.19 to 1567.97 | 0.1154846 to 0.1156707 | 0.4290465 to 0.4300382 | 22.3 |

## 2 nH

| Bench | Point | Complete | OUT minimum (V) | OUT maximum (V) | ≤ 3.30 V |
|---|---|---|---|---|---|
| `sw_full_l2` | `fs_125c_3.15v` | 7/7 | -0.1904503 to -0.1900115 | 3.297912 to 3.298869 | pass |
| `sw_full_l2` | `ff_-40c_3.15v` | 7/7 | -0.5041866 to -0.502436 | 3.491169 to 3.493049 | fail |
| `sw_full_l2` | `ss_-40c_3.15v` | 6/7 | -0.3626969 to -0.3599055 | 3.339463 to 3.340744 | fail |
| `sw_full_l2` | `ff_125c_3.15v` | 7/7 | -0.2269732 to -0.2255218 | 3.316135 to 3.317077 | fail |
| `sw_full_l2` | `fs_-40c_3.15v` | 6/7 | -0.3760005 to -0.3734722 | 3.22189 to 3.222157 | pass |
| `sw_full_l2` | `fs_27c_3.15v` | 5/7 | -0.2990064 to -0.2975702 | 3.330773 to 3.33206 | fail |
| `sw_full_l2` | `ff_-40c_3.00v` | 6/7 | -0.4521493 to -0.4502646 | 3.28443 to 3.285745 | pass |
| `sw_full_l2` | `ss_125c_3.15v` | 7/7 | -0.1771432 to -0.1763567 | 3.295235 to 3.295853 | pass |
| `sw_full_l2` | `sf_27c_3.15v` | 7/7 | -0.3072987 to -0.3059503 | 3.309533 to 3.313008 | fail |
| `sw_full_l2` | `ss_125c_2.85v` | 5/7 | -0.1494399 to -0.149043 | 2.97878 to 2.97925 | pass |
| `sw_lim_l2` | `fs_125c_3.15v` | 6/7 | -0.190338 to -0.1897872 | 3.297921 to 3.298587 | pass |
| `sw_lim_l2` | `ff_-40c_3.15v` | 5/7 | -0.5039137 to -0.5023621 | 3.49039 to 3.493053 | fail |
| `sw_lim_l2` | `ss_-40c_3.15v` | 4/7 | -0.3619422 to -0.3598346 | 3.339265 to 3.340597 | fail |
| `sw_lim_l2` | `ff_125c_3.15v` | 7/7 | -0.2265686 to -0.2251758 | 3.315795 to 3.316718 | fail |
| `sw_lim_l2` | `fs_-40c_3.15v` | 6/7 | -0.376406 to -0.3733517 | 3.221281 to 3.222072 | pass |
| `sw_lim_l2` | `fs_27c_3.15v` | 7/7 | -0.2986101 to -0.2974773 | 3.330852 to 3.332338 | fail |
| `sw_lim_l2` | `ff_-40c_3.00v` | 6/7 | -0.4520412 to -0.4500968 | 3.283576 to 3.285694 | pass |
| `sw_lim_l2` | `ss_125c_3.15v` | 6/7 | -0.1769924 to -0.1765789 | 3.295223 to 3.295649 | pass |
| `sw_lim_l2` | `sf_27c_3.15v` | 7/7 | -0.3071635 to -0.3061243 | 3.309391 to 3.312461 | fail |
| `sw_lim_l2` | `ss_125c_2.85v` | 7/7 | -0.1493979 to -0.1490443 | 2.978694 to 2.979202 | pass |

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
