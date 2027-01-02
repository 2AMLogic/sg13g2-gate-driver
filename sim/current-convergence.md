# Switching and absent-rail convergence

At all 61 selected points the completed runs agree on the compared functional grades. The largest HV terminal voltages are shown separately below. Of 224 [solver cases](current-convergence.csv), 219 completed. A step failure means ngspice could not advance. Terminated runs stopped externally. Neither contributes partial readings. Each range includes P45, both methods and at least one finer run.

P45 uses Gear with reltol 1e-4 and a maximum step of 100 ps for switching and 1 ns for absent rails. The 0 nH runs repeat with both methods at 75 ps and trtol 3, and with trapezoidal integration at 100 ps. The inductive comparisons use chgtol 1e-14, undamped trapezoidal integration at 100 ps and Gear at 75 ps with reltol 5e-5. `sw_full_l2` also includes trapezoidal runs at 75 ps with reltol 5e-5. The absent-rail runs use both methods at 1 ns and 500 ps, with trtol 3 at 500 ps. The 0 nH and absent-rail benches use chgtol 1e-18 and damp the trapezoidal current error with xmu 0.49.

The CSV gives SI values and signed extrema. Quiet current is the largest absolute sample 100–400 ns after either crossing. ST uses the full half-cycle. The absent-rail means average magnitudes in the original measurement windows.

## 0 nH

| Bench | Point | Complete | Rising DT (ps) | Falling DT (ps) | Larger charge (pC) | Larger peak (mA) | Quiet current (nA) |
|---|---|---|---|---|---|---|---|
| `sw_full_l0` | `ff_-40c_3.15v` | 3/4 | 636.1056 to 636.2457 | 507.5354 to 507.7037 | 0.04317004 to 0.04328995 | 0.6823576 to 0.6826173 | 0.0005406 |
| `sw_full_l0` | `sf_-40c_3.15v` | 4/4 | 763.7158 to 764.1222 | 659.5507 to 659.8489 | 0.0429978 to 0.04311145 | 0.6431157 to 0.6453513 | 0.000224 |
| `sw_full_l0` | `ff_27c_3.15v` | 4/4 | 726.7363 to 727.1095 | 666.373 to 666.6951 | 0.04431361 to 0.0443966 | 0.5532073 to 0.5546181 | 0.3694 |
| `sw_full_l0` | `sf_27c_3.15v` | 4/4 | 881.5357 to 881.8965 | 848.5853 to 849.0234 | 0.04400897 to 0.04412964 | 0.523575 to 0.5245052 | 0.1875 |
| `sw_full_l0` | `ff_125c_3.15v` | 4/4 | 868.2684 to 868.8427 | 955.1342 to 955.4039 | 0.1193123 to 0.1194078 | 0.4029356 to 0.4034366 | 157.9 |
| `sw_full_l0` | `sf_125c_3.15v` | 4/4 | 1062.256 to 1062.952 | 1179.446 to 1179.963 | 0.08929258 to 0.08936144 | 0.3841342 to 0.3852997 | 96.26 |
| `sw_full_l0` | `ss_-40c_2.85v` | 4/4 | 1337.876 to 1338.356 | 1157.475 to 1157.76 | 0.04171038 to 0.04182361 | 0.4816417 to 0.4823022 | 1.968e-05 |
| `sw_full_l0` | `ss_125c_2.85v` | 4/4 | 1857.164 to 1857.969 | 1916.104 to 1916.683 | 0.05268911 to 0.05278525 | 0.2935068 to 0.2944283 | 22.16 |
| `sw_lim_l0` | `ff_-40c_3.15v` | 4/4 | 636.0935 to 636.4191 | 507.5343 to 507.7688 | 0.04317138 to 0.04332458 | 0.6824207 to 0.6835591 | 0.0005402 |
| `sw_lim_l0` | `sf_-40c_3.15v` | 4/4 | 763.7724 to 764.123 | 659.5137 to 659.8502 | 0.0429824 to 0.04311207 | 0.6424146 to 0.6446236 | 0.0002242 |
| `sw_lim_l0` | `ff_27c_3.15v` | 4/4 | 726.7292 to 727.1117 | 666.3963 to 666.6819 | 0.04429097 to 0.0444017 | 0.5535377 to 0.5544422 | 0.3694 |
| `sw_lim_l0` | `sf_27c_3.15v` | 4/4 | 881.4985 to 881.9016 | 848.5828 to 849.0162 | 0.04400191 to 0.04413089 | 0.5235747 to 0.5252951 | 0.1875 |
| `sw_lim_l0` | `ff_125c_3.15v` | 4/4 | 868.3129 to 868.8581 | 955.0161 to 955.3815 | 0.1193004 to 0.1193953 | 0.4029161 to 0.4034638 | 157.9 |
| `sw_lim_l0` | `sf_125c_3.15v` | 4/4 | 1062.372 to 1062.979 | 1179.415 to 1179.981 | 0.08927455 to 0.08935695 | 0.3839909 to 0.3853087 | 96.26 |
| `sw_lim_l0` | `ss_-40c_2.85v` | 4/4 | 1337.86 to 1338.365 | 1157.448 to 1157.742 | 0.0417104 to 0.04182582 | 0.4816487 to 0.4823514 | 1.956e-05 |
| `sw_lim_l0` | `ss_125c_2.85v` | 4/4 | 1857.174 to 1857.972 | 1915.94 to 1916.68 | 0.05267768 to 0.05277664 | 0.2936042 to 0.294427 | 22.16 |

## Inductive leads

| Bench | Point | Complete | Falling DT (ps) | OUT minimum (V) | OUT maximum (V) |
|---|---|---|---|---|---|
| `sw_full_l2` | `tt_27c_3.15v` | 4/4 | 871.2099 to 872.2213 | -0.1198195 to -0.1193931 | 3.219476 to 3.220276 |
| `sw_full_l2` | `ff_27c_3.15v` | 4/4 | 666.5236 to 666.6965 | -0.09131135 to -0.08883677 | 3.239286 to 3.239382 |
| `sw_full_l2` | `ss_27c_3.15v` | 4/4 | 1132.35 to 1133.035 | -0.09374754 to -0.09135908 | 3.218223 to 3.21857 |
| `sw_full_l2` | `fs_27c_3.15v` | 4/4 | 895.4021 to 896.5441 | -0.102283 to -0.1007699 | 3.215095 to 3.215878 |
| `sw_full_l2` | `sf_27c_3.15v` | 3/4 | 850.0074 to 850.498 | -0.1252219 to -0.1243166 | 3.2236 to 3.224275 |
| `sw_full_l2` | `ff_-40c_3.15v` | 4/4 | 505.683 to 506.6993 | -0.09531153 to -0.09425327 | 3.288305 to 3.288739 |
| `sw_full_l2` | `ff_-40c_3.00v` | 4/4 | 589.1888 to 589.3259 | -0.0946682 to -0.09212209 | 3.124968 to 3.125244 |
| `sw_full_l2` | `ff_-40c_2.85v` | 4/4 | 673.4973 to 673.8133 | -0.1170045 to -0.1147199 | 2.944528 to 2.9447 |
| `sw_full_l2` | `sf_-40c_3.15v` | 4/4 | 662.5796 to 662.8193 | -0.121256 to -0.1192899 | 3.238518 to 3.238795 |
| `sw_full_l2` | `sf_-40c_2.85v` | 3/4 | 864.1155 to 865.0083 | -0.1335605 to -0.1334617 | 2.928765 to 2.929413 |
| `sw_full_l2` | `fs_-40c_3.15v` | 4/4 | 684.5632 to 684.7459 | -0.1569852 to -0.1553702 | 3.220175 to 3.220304 |
| `sw_full_l2` | `ss_-40c_2.85v` | 3/4 | 1152.347 to 1152.894 | -0.1082343 to -0.1067041 | 2.921085 to 2.921245 |
| `sw_full_l2` | `ff_125c_3.15v` | 4/4 | 957.7042 to 958.9464 | -0.09130436 to -0.09062232 | 3.188895 to 3.189646 |
| `sw_full_l2` | `ss_125c_2.85v` | 3/4 | 1906.426 to 1907.124 | -0.05299334 to -0.05255476 | 2.879539 to 2.8797 |
| `sw_lim_l2` | `tt_27c_3.15v` | 3/3 | 871.2287 to 871.9929 | -0.1199264 to -0.1196645 | 3.219443 to 3.22008 |
| `sw_lim_l2` | `ff_27c_3.15v` | 3/3 | 666.4548 to 666.5765 | -0.09066917 to -0.08889547 | 3.239144 to 3.239194 |
| `sw_lim_l2` | `ss_27c_3.15v` | 3/3 | 1132.462 to 1132.968 | -0.09316255 to -0.09142467 | 3.217981 to 3.218386 |
| `sw_lim_l2` | `fs_27c_3.15v` | 3/3 | 895.5907 to 896.0918 | -0.1022878 to -0.1014305 | 3.215 to 3.215696 |
| `sw_lim_l2` | `sf_27c_3.15v` | 3/3 | 849.9647 to 850.4845 | -0.1251349 to -0.124149 | 3.223583 to 3.224219 |
| `sw_lim_l2` | `ff_-40c_3.15v` | 3/3 | 505.6108 to 506.2941 | -0.09518957 to -0.09457148 | 3.288165 to 3.288471 |
| `sw_lim_l2` | `ff_-40c_3.00v` | 3/3 | 589.0084 to 589.1601 | -0.09397748 to -0.09180171 | 3.12487 to 3.125187 |
| `sw_lim_l2` | `ff_-40c_2.85v` | 3/3 | 673.4574 to 673.597 | -0.1164905 to -0.1145687 | 2.944545 to 2.944618 |
| `sw_lim_l2` | `sf_-40c_3.15v` | 3/3 | 662.4984 to 662.8045 | -0.1208038 to -0.119257 | 3.238541 to 3.238737 |
| `sw_lim_l2` | `sf_-40c_2.85v` | 3/3 | 864.1639 to 864.8055 | -0.133745 to -0.1334162 | 2.92871 to 2.929296 |
| `sw_lim_l2` | `fs_-40c_3.15v` | 3/3 | 684.4002 to 684.6798 | -0.1567096 to -0.1553452 | 3.220149 to 3.220258 |
| `sw_lim_l2` | `ss_-40c_2.85v` | 3/3 | 1152.244 to 1152.751 | -0.1081285 to -0.1067277 | 2.921179 to 2.921327 |
| `sw_lim_l2` | `ff_125c_3.15v` | 3/3 | 957.7545 to 958.6671 | -0.09108105 to -0.09045958 | 3.188737 to 3.189296 |
| `sw_lim_l2` | `ss_125c_2.85v` | 3/3 | 1906.46 to 1906.868 | -0.05295512 to -0.05255847 | 2.879538 to 2.8796 |
| `sw_full_l1` | `ff_-40c_3.15v` | 3/3 | 492.2562 to 492.4591 | -0.1044408 to -0.1031659 | 3.228959 to 3.22902 |
| `sw_full_l1` | `ff_27c_3.15v` | 3/3 | 668.0909 to 668.7001 | -0.07498149 to -0.07458654 | 3.189378 to 3.189758 |
| `sw_full_l1` | `ff_125c_3.15v` | 3/3 | 949.8277 to 950.2392 | -0.03169218 to -0.03108226 | 3.175829 to 3.176289 |
| `sw_full_lh2` | `ff_-40c_3.15v` | 3/3 | 502.5465 to 503.0423 | -0.003365469 to -0.003362412 | 3.1532 to 3.153201 |
| `sw_full_lh2` | `ff_27c_3.15v` | 3/3 | 666.6791 to 667.9348 | -0.003610644 to -0.003609269 | 3.15372 to 3.153722 |
| `sw_full_lh2` | `ff_125c_3.15v` | 3/3 | 955.9206 to 959.1289 | -0.003938577 to -0.003934708 | 3.154448 to 3.154457 |

### Largest HV terminal voltages

The range covers every completed setting at the indicated point, over all HV devices. Gate is VGS in the normal drive polarity: SOA.1 (ratified) at 27 °C, SOA.2 (proposed) elsewhere. VDS is SOA.4–5 (proposed). A range crossing 3.30 V leaves that grade unresolved. The P45 stress tables retain the single-run readings.

| Bench | Point | Terminal | Magnitude (V) | Row | Result |
|---|---|---|---|---|---|
| `sw_full_l2` | `tt_27c_3.15v` | gate | 3.273148 to 3.273478 | **SOA.1** | pass |
| `sw_full_l2` | `tt_27c_3.15v` | VDS | 3.273148 to 3.273478 | SOA.4–5 | pass |
| `sw_full_l2` | `ff_27c_3.15v` | gate | 3.280553 to 3.280871 | **SOA.1** | pass |
| `sw_full_l2` | `ff_27c_3.15v` | VDS | 3.280553 to 3.280871 | SOA.4–5 | pass |
| `sw_full_l2` | `ss_27c_3.15v` | gate | 3.275388 to 3.275683 | **SOA.1** | pass |
| `sw_full_l2` | `ss_27c_3.15v` | VDS | 3.275388 to 3.275683 | SOA.4–5 | pass |
| `sw_full_l2` | `fs_27c_3.15v` | gate | 3.272297 to 3.272349 | **SOA.1** | pass |
| `sw_full_l2` | `fs_27c_3.15v` | VDS | 3.272297 to 3.272349 | SOA.4–5 | pass |
| `sw_full_l2` | `sf_27c_3.15v` | gate | 3.274784 to 3.275097 | **SOA.1** | pass |
| `sw_full_l2` | `sf_27c_3.15v` | VDS | 3.274784 to 3.275097 | SOA.4–5 | pass |
| `sw_full_l2` | `ff_-40c_3.15v` | gate | 3.275479 to 3.275941 | SOA.2 | pass |
| `sw_full_l2` | `ff_-40c_3.15v` | VDS | 3.290811 to 3.292598 | SOA.4–5 | pass |
| `sw_full_l2` | `ff_-40c_3.00v` | gate | 3.118904 to 3.119190 | SOA.2 | pass |
| `sw_full_l2` | `ff_-40c_3.00v` | VDS | 3.132576 to 3.133902 | SOA.4–5 | pass |
| `sw_full_l2` | `ff_-40c_2.85v` | gate | 2.960773 to 2.960970 | SOA.2 | pass |
| `sw_full_l2` | `ff_-40c_2.85v` | VDS | 2.965436 to 2.968291 | SOA.4–5 | pass |
| `sw_full_l2` | `sf_-40c_3.15v` | gate | 3.278401 to 3.278888 | SOA.2 | pass |
| `sw_full_l2` | `sf_-40c_3.15v` | VDS | 3.278401 to 3.278888 | SOA.4–5 | pass |
| `sw_full_l2` | `sf_-40c_2.85v` | gate | 2.962229 to 2.962367 | SOA.2 | pass |
| `sw_full_l2` | `sf_-40c_2.85v` | VDS | 2.962229 to 2.962367 | SOA.4–5 | pass |
| `sw_full_l2` | `fs_-40c_3.15v` | gate | 3.275850 to 3.276242 | SOA.2 | pass |
| `sw_full_l2` | `fs_-40c_3.15v` | VDS | 3.275850 to 3.276242 | SOA.4–5 | pass |
| `sw_full_l2` | `ss_-40c_2.85v` | gate | 2.961626 to 2.961730 | SOA.2 | pass |
| `sw_full_l2` | `ss_-40c_2.85v` | VDS | 2.961626 to 2.961730 | SOA.4–5 | pass |
| `sw_full_l2` | `ff_125c_3.15v` | gate | 3.298060 to 3.298150 | SOA.2 | pass |
| `sw_full_l2` | `ff_125c_3.15v` | VDS | 3.298060 to 3.298150 | SOA.4–5 | pass |
| `sw_full_l2` | `ss_125c_2.85v` | gate | 2.953433 to 2.953533 | SOA.2 | pass |
| `sw_full_l2` | `ss_125c_2.85v` | VDS | 2.953433 to 2.953533 | SOA.4–5 | pass |
| `sw_lim_l2` | `tt_27c_3.15v` | gate | 3.262698 to 3.262921 | **SOA.1** | pass |
| `sw_lim_l2` | `tt_27c_3.15v` | VDS | 3.262698 to 3.262921 | SOA.4–5 | pass |
| `sw_lim_l2` | `ff_27c_3.15v` | gate | 3.266705 to 3.266987 | **SOA.1** | pass |
| `sw_lim_l2` | `ff_27c_3.15v` | VDS | 3.266705 to 3.266987 | SOA.4–5 | pass |
| `sw_lim_l2` | `ss_27c_3.15v` | gate | 3.262319 to 3.262429 | **SOA.1** | pass |
| `sw_lim_l2` | `ss_27c_3.15v` | VDS | 3.262319 to 3.262429 | SOA.4–5 | pass |
| `sw_lim_l2` | `fs_27c_3.15v` | gate | 3.261204 to 3.261481 | **SOA.1** | pass |
| `sw_lim_l2` | `fs_27c_3.15v` | VDS | 3.261204 to 3.261481 | SOA.4–5 | pass |
| `sw_lim_l2` | `sf_27c_3.15v` | gate | 3.262541 to 3.262731 | **SOA.1** | pass |
| `sw_lim_l2` | `sf_27c_3.15v` | VDS | 3.262541 to 3.262731 | SOA.4–5 | pass |
| `sw_lim_l2` | `ff_-40c_3.15v` | gate | 3.266988 to 3.267064 | SOA.2 | pass |
| `sw_lim_l2` | `ff_-40c_3.15v` | VDS | 3.290880 to 3.292271 | SOA.4–5 | pass |
| `sw_lim_l2` | `ff_-40c_3.00v` | gate | 3.107288 to 3.107353 | SOA.2 | pass |
| `sw_lim_l2` | `ff_-40c_3.00v` | VDS | 3.132610 to 3.133886 | SOA.4–5 | pass |
| `sw_lim_l2` | `ff_-40c_2.85v` | gate | 2.947646 to 2.947701 | SOA.2 | pass |
| `sw_lim_l2` | `ff_-40c_2.85v` | VDS | 2.966995 to 2.968272 | SOA.4–5 | pass |
| `sw_lim_l2` | `sf_-40c_3.15v` | gate | 3.263585 to 3.263768 | SOA.2 | pass |
| `sw_lim_l2` | `sf_-40c_3.15v` | VDS | 3.266693 to 3.267462 | SOA.4–5 | pass |
| `sw_lim_l2` | `sf_-40c_2.85v` | gate | 2.938040 to 2.938084 | SOA.2 | pass |
| `sw_lim_l2` | `sf_-40c_2.85v` | VDS | 2.953232 to 2.954842 | SOA.4–5 | pass |
| `sw_lim_l2` | `fs_-40c_3.15v` | gate | 3.264421 to 3.264639 | SOA.2 | pass |
| `sw_lim_l2` | `fs_-40c_3.15v` | VDS | 3.264421 to 3.264639 | SOA.4–5 | pass |
| `sw_lim_l2` | `ss_-40c_2.85v` | gate | 2.931624 to 2.931654 | SOA.2 | pass |
| `sw_lim_l2` | `ss_-40c_2.85v` | VDS | 2.938140 to 2.940131 | SOA.4–5 | pass |
| `sw_lim_l2` | `ff_125c_3.15v` | gate | 3.284017 to 3.284547 | SOA.2 | pass |
| `sw_lim_l2` | `ff_125c_3.15v` | VDS | 3.284017 to 3.284547 | SOA.4–5 | pass |
| `sw_lim_l2` | `ss_125c_2.85v` | gate | 2.935306 to 2.935440 | SOA.2 | pass |
| `sw_lim_l2` | `ss_125c_2.85v` | VDS | 2.935306 to 2.935440 | SOA.4–5 | pass |
| `sw_full_l1` | `ff_-40c_3.15v` | gate | 3.275953 to 3.276319 | SOA.2 | pass |
| `sw_full_l1` | `ff_-40c_3.15v` | VDS | 3.291395 to 3.292123 | SOA.4–5 | pass |
| `sw_full_l1` | `ff_27c_3.15v` | gate | 3.282940 to 3.283026 | **SOA.1** | pass |
| `sw_full_l1` | `ff_27c_3.15v` | VDS | 3.282940 to 3.283026 | SOA.4–5 | pass |
| `sw_full_l1` | `ff_125c_3.15v` | gate | 3.300717 to 3.300836 | SOA.2 | fail |
| `sw_full_l1` | `ff_125c_3.15v` | VDS | 3.300717 to 3.300836 | SOA.4–5 | fail |
| `sw_full_lh2` | `ff_-40c_3.15v` | gate | 3.274358 to 3.275978 | SOA.2 | pass |
| `sw_full_lh2` | `ff_-40c_3.15v` | VDS | 3.310146 to 3.310731 | SOA.4–5 | fail |
| `sw_full_lh2` | `ff_27c_3.15v` | gate | 3.285692 to 3.286031 | **SOA.1** | pass |
| `sw_full_lh2` | `ff_27c_3.15v` | VDS | 3.285692 to 3.286031 | SOA.4–5 | pass |
| `sw_full_lh2` | `ff_125c_3.15v` | gate | 3.303416 to 3.303834 | SOA.2 | fail |
| `sw_full_lh2` | `ff_125c_3.15v` | VDS | 3.303416 to 3.303834 | SOA.4–5 | fail |
| `sw_full_l0` | `ff_-40c_3.15v` | gate | 3.277199 to 3.277523 | SOA.2 | pass |
| `sw_full_l0` | `ff_-40c_3.15v` | VDS | 3.284017 to 3.284124 | SOA.4–5 | pass |
| `sw_full_l0` | `sf_-40c_3.15v` | gate | 3.279704 to 3.280030 | SOA.2 | pass |
| `sw_full_l0` | `sf_-40c_3.15v` | VDS | 3.279704 to 3.280030 | SOA.4–5 | pass |
| `sw_full_l0` | `ff_27c_3.15v` | gate | 3.286058 to 3.286266 | **SOA.1** | pass |
| `sw_full_l0` | `ff_27c_3.15v` | VDS | 3.286058 to 3.286266 | SOA.4–5 | pass |
| `sw_full_l0` | `sf_27c_3.15v` | gate | 3.276467 to 3.276579 | **SOA.1** | pass |
| `sw_full_l0` | `sf_27c_3.15v` | VDS | 3.276467 to 3.276579 | SOA.4–5 | pass |
| `sw_full_l0` | `ff_125c_3.15v` | gate | 3.303826 to 3.303875 | SOA.2 | fail |
| `sw_full_l0` | `ff_125c_3.15v` | VDS | 3.303826 to 3.303875 | SOA.4–5 | fail |
| `sw_full_l0` | `sf_125c_3.15v` | gate | 3.296543 to 3.296759 | SOA.2 | pass |
| `sw_full_l0` | `sf_125c_3.15v` | VDS | 3.296543 to 3.296759 | SOA.4–5 | pass |
| `sw_full_l0` | `ss_-40c_2.85v` | gate | 2.962022 to 2.962117 | SOA.2 | pass |
| `sw_full_l0` | `ss_-40c_2.85v` | VDS | 2.962022 to 2.962117 | SOA.4–5 | pass |
| `sw_full_l0` | `ss_125c_2.85v` | gate | 2.953670 to 2.953890 | SOA.2 | pass |
| `sw_full_l0` | `ss_125c_2.85v` | VDS | 2.953670 to 2.953890 | SOA.4–5 | pass |
| `sw_lim_l0` | `ff_-40c_3.15v` | gate | 3.265700 to 3.266042 | SOA.2 | pass |
| `sw_lim_l0` | `ff_-40c_3.15v` | VDS | 3.283955 to 3.284171 | SOA.4–5 | pass |
| `sw_lim_l0` | `sf_-40c_3.15v` | gate | 3.265082 to 3.265295 | SOA.2 | pass |
| `sw_lim_l0` | `sf_-40c_3.15v` | VDS | 3.273095 to 3.273235 | SOA.4–5 | pass |
| `sw_lim_l0` | `ff_27c_3.15v` | gate | 3.273705 to 3.273726 | **SOA.1** | pass |
| `sw_lim_l0` | `ff_27c_3.15v` | VDS | 3.273705 to 3.273726 | SOA.4–5 | pass |
| `sw_lim_l0` | `sf_27c_3.15v` | gate | 3.263679 to 3.264026 | **SOA.1** | pass |
| `sw_lim_l0` | `sf_27c_3.15v` | VDS | 3.263679 to 3.264026 | SOA.4–5 | pass |
| `sw_lim_l0` | `ff_125c_3.15v` | gate | 3.289187 to 3.289247 | SOA.2 | pass |
| `sw_lim_l0` | `ff_125c_3.15v` | VDS | 3.289187 to 3.289247 | SOA.4–5 | pass |
| `sw_lim_l0` | `sf_125c_3.15v` | gate | 3.265498 to 3.265555 | SOA.2 | pass |
| `sw_lim_l0` | `sf_125c_3.15v` | VDS | 3.265498 to 3.265555 | SOA.4–5 | pass |
| `sw_lim_l0` | `ss_-40c_2.85v` | gate | 2.931642 to 2.931769 | SOA.2 | pass |
| `sw_lim_l0` | `ss_-40c_2.85v` | VDS | 2.953052 to 2.953347 | SOA.4–5 | pass |
| `sw_lim_l0` | `ss_125c_2.85v` | gate | 2.935393 to 2.935851 | SOA.2 | pass |
| `sw_lim_l0` | `ss_125c_2.85v` | VDS | 2.935393 to 2.935851 | SOA.4–5 | pass |

## Absent rails

| Bench | Point | Complete | Largest graded peak (µA) | Larger IN mean (nA) | Absent mean (nA) |
|---|---|---|---|---|---|
| `seq_vddh_absent_toggle` | `fs_27c_2.85v` | 4/4 | 30.48622 to 30.51988 | 0.03555952 to 0.1213218 | 0.2704288 to 0.2711641 |
| `seq_vddh_absent_toggle` | `ff_-40c_3.15v` | 4/4 | 51.54991 to 51.73914 | 0.252135 to 0.266631 | 0.1856946 to 0.1864147 |
| `seq_vddh_absent_toggle` | `ff_125c_3.15v` | 4/4 | 38.44083 to 38.61123 | 0.6334946 to 0.6458317 | 1.268944 to 1.269911 |
| `seq_vddl_absent_hi` | `ff_125c_2.85v` | 4/4 | 0.08045568 to 0.08053183 | 0.8772976 to 0.8772977 | 0.03746427 to 0.03746427 |
| `seq_vddl_absent_hi` | `sf_-40c_2.85v` | 4/4 | 0.02921959 to 0.02930849 | 0.0512534 to 0.05125345 | 0.606761 to 0.6067688 |
| `seq_vddl_absent_hi` | `ss_27c_3.15v` | 4/4 | 0.02509173 to 0.02511389 | 0.03418348 to 0.03418353 | 0.7823567 to 0.7823671 |
| `seq_vddl_absent_toggle` | `ff_125c_2.85v` | 4/4 | 15.09234 to 15.32548 | 0.1416239 to 0.1883646 | 1.705204 to 1.70612 |
| `seq_vddl_absent_toggle` | `ff_-40c_3.15v` | 4/4 | 15.30416 to 15.59647 | 0.009921382 to 0.1172327 | 0.9930656 to 0.9937454 |
| `seq_vddl_absent_toggle` | `ss_125c_2.85v` | 4/4 | 14.39925 to 14.60599 | 0.03772933 to 0.1390625 | 0.09024401 to 0.1476197 |
| `seq_vddl_absent_toggle` | `ff_125c_3.15v` | 4/4 | 15.0845 to 15.32571 | 0.1416319 to 0.1883707 | 1.705313 to 1.706891 |
| `seq_vddl_absent_toggle` | `ss_125c_3.00v` | 4/4 | 14.3977 to 14.60599 | 0.03835392 to 0.1394833 | 0.02842327 to 0.09939743 |
