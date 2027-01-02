* sg13g2-gate-driver -- top-level gate driver (flat, primitive devices only)
* Generated once by design/tools/place_gate_driver.py; this .sch is the source.
* Ports: VDDH=vddh  VDDL=vddl  GND=vss  IN=in  OUT=out
G {}
K {}
V {}
S {}
E {}
C {sg13g2_pr/sg13_lv_nmos.sym} 400 -400 0 0 {name=IINP w=1u l=0.13u ng=1 m=1 model=sg13_lv_nmos}
N 420 -430 420 -470 {}
C {devices/iopin.sym} 420 -470 0 0 {name=port_in lab=in}
C {devices/lab_pin.sym} 420 -430 0 0 {name=p1_in lab=in}
N 380 -400 340 -400 {}
C {devices/iopin.sym} 340 -400 0 0 {name=port_vddl lab=vddl}
C {devices/lab_pin.sym} 380 -400 0 0 {name=p1_vddl lab=vddl}
C {devices/lab_pin.sym} 420 -370 0 0 {name=p1_ing lab=ing}
N 420 -400 460 -400 {}
C {devices/iopin.sym} 460 -400 0 0 {name=port_vss lab=vss}
C {devices/lab_pin.sym} 420 -400 0 0 {name=p1_vss lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 640 -400 0 0 {name=IIP1 w=1u l=0.13u ng=1 m=1 model=sg13_lv_pmos}
C {devices/lab_pin.sym} 660 -370 0 0 {name=p2_inb lab=inb}
C {devices/lab_pin.sym} 620 -400 0 0 {name=p2_ing lab=ing}
C {devices/lab_pin.sym} 660 -430 0 0 {name=p2_vddl lab=vddl}
C {devices/lab_pin.sym} 660 -400 0 0 {name=p2_vddl lab=vddl}
C {sg13g2_pr/sg13_lv_nmos.sym} 880 -400 0 0 {name=IIN1 w=2u l=0.13u ng=1 m=1 model=sg13_lv_nmos}
C {devices/lab_pin.sym} 900 -430 0 0 {name=p3_inb lab=inb}
C {devices/lab_pin.sym} 860 -400 0 0 {name=p3_ing lab=ing}
C {devices/lab_pin.sym} 900 -370 0 0 {name=p3_vss lab=vss}
C {devices/lab_pin.sym} 900 -400 0 0 {name=p3_vss lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 1120 -400 0 0 {name=IIP2 w=2u l=0.13u ng=1 m=1 model=sg13_lv_pmos}
C {devices/lab_pin.sym} 1140 -370 0 0 {name=p4_in2 lab=in2}
C {devices/lab_pin.sym} 1100 -400 0 0 {name=p4_inb lab=inb}
C {devices/lab_pin.sym} 1140 -430 0 0 {name=p4_vddl lab=vddl}
C {devices/lab_pin.sym} 1140 -400 0 0 {name=p4_vddl lab=vddl}
C {sg13g2_pr/sg13_lv_nmos.sym} 1360 -400 0 0 {name=IIN2 w=4u l=0.13u ng=1 m=1 model=sg13_lv_nmos}
C {devices/lab_pin.sym} 1380 -430 0 0 {name=p5_in2 lab=in2}
C {devices/lab_pin.sym} 1340 -400 0 0 {name=p5_inb lab=inb}
C {devices/lab_pin.sym} 1380 -370 0 0 {name=p5_vss lab=vss}
C {devices/lab_pin.sym} 1380 -400 0 0 {name=p5_vss lab=vss}
C {sg13g2_pr/sg13_hv_pmos.sym} 1600 -400 0 0 {name=LSP1 w=2.5u l=3u ng=1 m=1 model=sg13_hv_pmos}
C {devices/lab_pin.sym} 1620 -370 0 0 {name=p6_a lab=a}
C {devices/lab_pin.sym} 1580 -400 0 0 {name=p6_b lab=b}
N 1620 -430 1620 -470 {}
C {devices/iopin.sym} 1620 -470 0 0 {name=port_vddh lab=vddh}
C {devices/lab_pin.sym} 1620 -430 0 0 {name=p6_vddh lab=vddh}
C {devices/lab_pin.sym} 1620 -400 0 0 {name=p6_vddh lab=vddh}
C {sg13g2_pr/sg13_hv_pmos.sym} 1840 -400 0 0 {name=LSP2 w=2.5u l=3u ng=1 m=1 model=sg13_hv_pmos}
C {devices/lab_pin.sym} 1860 -370 0 0 {name=p7_b lab=b}
C {devices/lab_pin.sym} 1820 -400 0 0 {name=p7_a lab=a}
C {devices/lab_pin.sym} 1860 -430 0 0 {name=p7_vddh lab=vddh}
C {devices/lab_pin.sym} 1860 -400 0 0 {name=p7_vddh lab=vddh}
C {sg13g2_pr/sg13_hv_nmos.sym} 2080 -400 0 0 {name=LSN1 w=6u l=0.6u ng=1 m=1 model=sg13_hv_nmos}
C {devices/lab_pin.sym} 2100 -430 0 0 {name=p8_a lab=a}
C {devices/lab_pin.sym} 2060 -400 0 0 {name=p8_in2 lab=in2}
C {devices/lab_pin.sym} 2100 -370 0 0 {name=p8_vss lab=vss}
C {devices/lab_pin.sym} 2100 -400 0 0 {name=p8_vss lab=vss}
C {sg13g2_pr/sg13_hv_nmos.sym} 400 -600 0 0 {name=LSN2 w=6u l=0.6u ng=1 m=1 model=sg13_hv_nmos}
C {devices/lab_pin.sym} 420 -630 0 0 {name=p9_b lab=b}
C {devices/lab_pin.sym} 380 -600 0 0 {name=p9_inb lab=inb}
C {devices/lab_pin.sym} 420 -570 0 0 {name=p9_vss lab=vss}
C {devices/lab_pin.sym} 420 -600 0 0 {name=p9_vss lab=vss}
C {sg13g2_pr/sg13_hv_nmos.sym} 640 -600 0 0 {name=LSN3 w=2u l=0.6u ng=1 m=1 model=sg13_hv_nmos}
C {devices/lab_pin.sym} 660 -630 0 0 {name=p10_a lab=a}
C {devices/lab_pin.sym} 620 -600 0 0 {name=p10_b lab=b}
C {devices/lab_pin.sym} 660 -570 0 0 {name=p10_vss lab=vss}
C {devices/lab_pin.sym} 660 -600 0 0 {name=p10_vss lab=vss}
C {sg13g2_pr/sg13_hv_nmos.sym} 880 -600 0 0 {name=LSN4 w=2u l=0.6u ng=1 m=1 model=sg13_hv_nmos}
C {devices/lab_pin.sym} 900 -630 0 0 {name=p11_b lab=b}
C {devices/lab_pin.sym} 860 -600 0 0 {name=p11_a lab=a}
C {devices/lab_pin.sym} 900 -570 0 0 {name=p11_vss lab=vss}
C {devices/lab_pin.sym} 900 -600 0 0 {name=p11_vss lab=vss}
C {sg13g2_pr/sg13_hv_nmos.sym} 1120 -600 0 0 {name=LSA w=25u l=0.6u ng=1 m=1 model=sg13_hv_nmos}
C {devices/lab_pin.sym} 1140 -630 0 0 {name=p12_a lab=a}
C {devices/lab_pin.sym} 1100 -600 0 0 {name=p12_a lab=a}
C {devices/lab_pin.sym} 1140 -570 0 0 {name=p12_a lab=a}
C {devices/lab_pin.sym} 1140 -600 0 0 {name=p12_vss lab=vss}
C {sg13g2_pr/sg13_hv_nmos.sym} 1360 -600 0 0 {name=LSB w=25u l=0.6u ng=1 m=1 model=sg13_hv_nmos}
C {devices/lab_pin.sym} 1380 -630 0 0 {name=p13_b lab=b}
C {devices/lab_pin.sym} 1340 -600 0 0 {name=p13_b lab=b}
C {devices/lab_pin.sym} 1380 -570 0 0 {name=p13_b lab=b}
C {devices/lab_pin.sym} 1380 -600 0 0 {name=p13_vss lab=vss}
C {sg13g2_pr/sg13_hv_pmos.sym} 1600 -600 0 0 {name=BBP1 w=2u l=0.6u ng=1 m=1 model=sg13_hv_pmos}
C {devices/lab_pin.sym} 1620 -570 0 0 {name=p14_pgbb lab=pgbb}
C {devices/lab_pin.sym} 1580 -600 0 0 {name=p14_a lab=a}
C {devices/lab_pin.sym} 1620 -630 0 0 {name=p14_vddh lab=vddh}
C {devices/lab_pin.sym} 1620 -600 0 0 {name=p14_vddh lab=vddh}
C {sg13g2_pr/sg13_hv_pmos.sym} 1840 -600 0 0 {name=BBP2 w=2u l=0.6u ng=1 m=1 model=sg13_hv_pmos}
C {devices/lab_pin.sym} 1860 -570 0 0 {name=p15_pgb lab=pgb}
C {devices/lab_pin.sym} 1820 -600 0 0 {name=p15_ng lab=ng}
C {devices/lab_pin.sym} 1860 -630 0 0 {name=p15_pgbb lab=pgbb}
C {devices/lab_pin.sym} 1860 -600 0 0 {name=p15_vddh lab=vddh}
C {sg13g2_pr/sg13_hv_nmos.sym} 2080 -600 0 0 {name=BBN1 w=2u l=0.6u ng=1 m=1 model=sg13_hv_nmos}
C {devices/lab_pin.sym} 2100 -630 0 0 {name=p16_pgb lab=pgb}
C {devices/lab_pin.sym} 2060 -600 0 0 {name=p16_a lab=a}
C {devices/lab_pin.sym} 2100 -570 0 0 {name=p16_vss lab=vss}
C {devices/lab_pin.sym} 2100 -600 0 0 {name=p16_vss lab=vss}
C {sg13g2_pr/sg13_hv_nmos.sym} 400 -800 0 0 {name=BBN2 w=2u l=0.6u ng=1 m=1 model=sg13_hv_nmos}
C {devices/lab_pin.sym} 420 -830 0 0 {name=p17_pgb lab=pgb}
C {devices/lab_pin.sym} 380 -800 0 0 {name=p17_ng lab=ng}
C {devices/lab_pin.sym} 420 -770 0 0 {name=p17_vss lab=vss}
C {devices/lab_pin.sym} 420 -800 0 0 {name=p17_vss lab=vss}
C {sg13g2_pr/sg13_hv_pmos.sym} 640 -800 0 0 {name=BBP3 w=2u l=0.6u ng=1 m=1 model=sg13_hv_pmos}
C {devices/lab_pin.sym} 660 -770 0 0 {name=p18_ngbb lab=ngbb}
C {devices/lab_pin.sym} 620 -800 0 0 {name=p18_b lab=b}
C {devices/lab_pin.sym} 660 -830 0 0 {name=p18_vddh lab=vddh}
C {devices/lab_pin.sym} 660 -800 0 0 {name=p18_vddh lab=vddh}
C {sg13g2_pr/sg13_hv_pmos.sym} 880 -800 0 0 {name=BBP4 w=2u l=0.6u ng=1 m=1 model=sg13_hv_pmos}
C {devices/lab_pin.sym} 900 -770 0 0 {name=p19_ng lab=ng}
C {devices/lab_pin.sym} 860 -800 0 0 {name=p19_pgb lab=pgb}
C {devices/lab_pin.sym} 900 -830 0 0 {name=p19_ngbb lab=ngbb}
C {devices/lab_pin.sym} 900 -800 0 0 {name=p19_vddh lab=vddh}
C {sg13g2_pr/sg13_hv_nmos.sym} 1120 -800 0 0 {name=BBN3 w=2u l=0.6u ng=1 m=1 model=sg13_hv_nmos}
C {devices/lab_pin.sym} 1140 -830 0 0 {name=p20_ng lab=ng}
C {devices/lab_pin.sym} 1100 -800 0 0 {name=p20_b lab=b}
C {devices/lab_pin.sym} 1140 -770 0 0 {name=p20_vss lab=vss}
C {devices/lab_pin.sym} 1140 -800 0 0 {name=p20_vss lab=vss}
C {sg13g2_pr/sg13_hv_nmos.sym} 1360 -800 0 0 {name=BBN4 w=2u l=0.6u ng=1 m=1 model=sg13_hv_nmos}
C {devices/lab_pin.sym} 1380 -830 0 0 {name=p21_ng lab=ng}
C {devices/lab_pin.sym} 1340 -800 0 0 {name=p21_pgb lab=pgb}
C {devices/lab_pin.sym} 1380 -770 0 0 {name=p21_vss lab=vss}
C {devices/lab_pin.sym} 1380 -800 0 0 {name=p21_vss lab=vss}
C {sg13g2_pr/sg13_hv_nmos.sym} 1600 -800 0 0 {name=BBC1 w=45u l=0.6u ng=1 m=1 model=sg13_hv_nmos}
C {devices/lab_pin.sym} 1620 -830 0 0 {name=p22_pgb lab=pgb}
C {devices/lab_pin.sym} 1580 -800 0 0 {name=p22_pgb lab=pgb}
C {devices/lab_pin.sym} 1620 -770 0 0 {name=p22_pgb lab=pgb}
C {devices/lab_pin.sym} 1620 -800 0 0 {name=p22_vss lab=vss}
C {sg13g2_pr/sg13_hv_nmos.sym} 1840 -800 0 0 {name=BBC2 w=45u l=0.6u ng=1 m=1 model=sg13_hv_nmos}
C {devices/lab_pin.sym} 1860 -830 0 0 {name=p23_ng lab=ng}
C {devices/lab_pin.sym} 1820 -800 0 0 {name=p23_ng lab=ng}
C {devices/lab_pin.sym} 1860 -770 0 0 {name=p23_ng lab=ng}
C {devices/lab_pin.sym} 1860 -800 0 0 {name=p23_vss lab=vss}
C {sg13g2_pr/sg13_hv_pmos.sym} 2080 -800 0 0 {name=PG1P w=8u l=0.5u ng=1 m=1 model=sg13_hv_pmos}
C {devices/lab_pin.sym} 2100 -770 0 0 {name=p24_pg1 lab=pg1}
C {devices/lab_pin.sym} 2060 -800 0 0 {name=p24_pgb lab=pgb}
C {devices/lab_pin.sym} 2100 -830 0 0 {name=p24_vddh lab=vddh}
C {devices/lab_pin.sym} 2100 -800 0 0 {name=p24_vddh lab=vddh}
C {sg13g2_pr/sg13_hv_nmos.sym} 400 -1000 0 0 {name=PG1N w=4u l=0.6u ng=1 m=1 model=sg13_hv_nmos}
C {devices/lab_pin.sym} 420 -1030 0 0 {name=p25_pg1 lab=pg1}
C {devices/lab_pin.sym} 380 -1000 0 0 {name=p25_pgb lab=pgb}
C {devices/lab_pin.sym} 420 -970 0 0 {name=p25_vss lab=vss}
C {devices/lab_pin.sym} 420 -1000 0 0 {name=p25_vss lab=vss}
C {sg13g2_pr/sg13_hv_pmos.sym} 640 -1000 0 0 {name=PG2P w=32u l=0.5u ng=1 m=1 model=sg13_hv_pmos}
C {devices/lab_pin.sym} 660 -970 0 0 {name=p26_pg2 lab=pg2}
C {devices/lab_pin.sym} 620 -1000 0 0 {name=p26_pg1 lab=pg1}
C {devices/lab_pin.sym} 660 -1030 0 0 {name=p26_vddh lab=vddh}
C {devices/lab_pin.sym} 660 -1000 0 0 {name=p26_vddh lab=vddh}
C {sg13g2_pr/sg13_hv_nmos.sym} 880 -1000 0 0 {name=PG2N w=16u l=0.6u ng=1 m=1 model=sg13_hv_nmos}
C {devices/lab_pin.sym} 900 -1030 0 0 {name=p27_pg2 lab=pg2}
C {devices/lab_pin.sym} 860 -1000 0 0 {name=p27_pg1 lab=pg1}
C {devices/lab_pin.sym} 900 -970 0 0 {name=p27_vss lab=vss}
C {devices/lab_pin.sym} 900 -1000 0 0 {name=p27_vss lab=vss}
C {sg13g2_pr/sg13_hv_pmos.sym} 1120 -1000 0 0 {name=PG3P w=150u l=0.5u ng=1 m=2 model=sg13_hv_pmos}
C {devices/lab_pin.sym} 1140 -970 0 0 {name=p28_pg lab=pg}
C {devices/lab_pin.sym} 1100 -1000 0 0 {name=p28_pg2 lab=pg2}
C {devices/lab_pin.sym} 1140 -1030 0 0 {name=p28_vddh lab=vddh}
C {devices/lab_pin.sym} 1140 -1000 0 0 {name=p28_vddh lab=vddh}
C {sg13g2_pr/sg13_hv_pmos.sym} 1360 -1000 0 0 {name=PG3Q w=150u l=0.5u ng=1 m=2 model=sg13_hv_pmos}
C {devices/lab_pin.sym} 1380 -970 0 0 {name=p29_pg lab=pg}
C {devices/lab_pin.sym} 1340 -1000 0 0 {name=p29_uvok lab=uvok}
C {devices/lab_pin.sym} 1380 -1030 0 0 {name=p29_vddh lab=vddh}
C {devices/lab_pin.sym} 1380 -1000 0 0 {name=p29_vddh lab=vddh}
C {sg13g2_pr/sg13_hv_nmos.sym} 1600 -1000 0 0 {name=PG3N w=30u l=0.6u ng=1 m=2 model=sg13_hv_nmos}
C {devices/lab_pin.sym} 1620 -1030 0 0 {name=p30_pg lab=pg}
C {devices/lab_pin.sym} 1580 -1000 0 0 {name=p30_pg2 lab=pg2}
C {devices/lab_pin.sym} 1620 -970 0 0 {name=p30_pgd lab=pgd}
C {devices/lab_pin.sym} 1620 -1000 0 0 {name=p30_vss lab=vss}
C {sg13g2_pr/sg13_hv_nmos.sym} 1840 -1000 0 0 {name=PG3M w=30u l=0.6u ng=1 m=2 model=sg13_hv_nmos}
C {devices/lab_pin.sym} 1860 -1030 0 0 {name=p31_pgd lab=pgd}
C {devices/lab_pin.sym} 1820 -1000 0 0 {name=p31_uvok lab=uvok}
C {devices/lab_pin.sym} 1860 -970 0 0 {name=p31_vss lab=vss}
C {devices/lab_pin.sym} 1860 -1000 0 0 {name=p31_vss lab=vss}
C {sg13g2_pr/sg13_hv_pmos.sym} 2080 -1000 0 0 {name=OPM w=20u l=0.5u ng=1 m=120 model=sg13_hv_pmos}
N 2100 -970 2100 -930 {}
C {devices/iopin.sym} 2100 -930 0 0 {name=port_out lab=out}
C {devices/lab_pin.sym} 2100 -970 0 0 {name=p32_out lab=out}
C {devices/lab_pin.sym} 2060 -1000 0 0 {name=p32_pg lab=pg}
C {devices/lab_pin.sym} 2100 -1030 0 0 {name=p32_vhp lab=vhp}
C {devices/lab_pin.sym} 2100 -1000 0 0 {name=p32_vddh lab=vddh}
C {sg13g2_pr/sg13_hv_pmos.sym} 400 -1200 0 0 {name=NG1P w=8u l=0.5u ng=1 m=1 model=sg13_hv_pmos}
C {devices/lab_pin.sym} 420 -1170 0 0 {name=p33_ng1 lab=ng1}
C {devices/lab_pin.sym} 380 -1200 0 0 {name=p33_ng lab=ng}
C {devices/lab_pin.sym} 420 -1230 0 0 {name=p33_vddh lab=vddh}
C {devices/lab_pin.sym} 420 -1200 0 0 {name=p33_vddh lab=vddh}
C {sg13g2_pr/sg13_hv_nmos.sym} 640 -1200 0 0 {name=NG1N w=4u l=0.6u ng=1 m=1 model=sg13_hv_nmos}
C {devices/lab_pin.sym} 660 -1230 0 0 {name=p34_ng1 lab=ng1}
C {devices/lab_pin.sym} 620 -1200 0 0 {name=p34_ng lab=ng}
C {devices/lab_pin.sym} 660 -1170 0 0 {name=p34_vss lab=vss}
C {devices/lab_pin.sym} 660 -1200 0 0 {name=p34_vss lab=vss}
C {sg13g2_pr/sg13_hv_pmos.sym} 880 -1200 0 0 {name=NG2P w=32u l=0.5u ng=1 m=1 model=sg13_hv_pmos}
C {devices/lab_pin.sym} 900 -1170 0 0 {name=p35_ng2 lab=ng2}
C {devices/lab_pin.sym} 860 -1200 0 0 {name=p35_ng1 lab=ng1}
C {devices/lab_pin.sym} 900 -1230 0 0 {name=p35_vddh lab=vddh}
C {devices/lab_pin.sym} 900 -1200 0 0 {name=p35_vddh lab=vddh}
C {sg13g2_pr/sg13_hv_nmos.sym} 1120 -1200 0 0 {name=NG2N w=16u l=0.6u ng=1 m=1 model=sg13_hv_nmos}
C {devices/lab_pin.sym} 1140 -1230 0 0 {name=p36_ng2 lab=ng2}
C {devices/lab_pin.sym} 1100 -1200 0 0 {name=p36_ng1 lab=ng1}
C {devices/lab_pin.sym} 1140 -1170 0 0 {name=p36_vss lab=vss}
C {devices/lab_pin.sym} 1140 -1200 0 0 {name=p36_vss lab=vss}
C {sg13g2_pr/sg13_hv_pmos.sym} 1360 -1200 0 0 {name=NG3P w=128u l=0.5u ng=1 m=1 model=sg13_hv_pmos}
C {devices/lab_pin.sym} 1380 -1170 0 0 {name=p37_ng3 lab=ng3}
C {devices/lab_pin.sym} 1340 -1200 0 0 {name=p37_ng2 lab=ng2}
C {devices/lab_pin.sym} 1380 -1230 0 0 {name=p37_vddh lab=vddh}
C {devices/lab_pin.sym} 1380 -1200 0 0 {name=p37_vddh lab=vddh}
C {sg13g2_pr/sg13_hv_nmos.sym} 1600 -1200 0 0 {name=NG3N w=64u l=0.6u ng=1 m=1 model=sg13_hv_nmos}
C {devices/lab_pin.sym} 1620 -1230 0 0 {name=p38_ng3 lab=ng3}
C {devices/lab_pin.sym} 1580 -1200 0 0 {name=p38_ng2 lab=ng2}
C {devices/lab_pin.sym} 1620 -1170 0 0 {name=p38_vss lab=vss}
C {devices/lab_pin.sym} 1620 -1200 0 0 {name=p38_vss lab=vss}
C {sg13g2_pr/sg13_hv_pmos.sym} 1840 -1200 0 0 {name=NG4P w=100u l=0.5u ng=1 m=2 model=sg13_hv_pmos}
C {devices/lab_pin.sym} 1860 -1170 0 0 {name=p39_ngf lab=ngf}
C {devices/lab_pin.sym} 1820 -1200 0 0 {name=p39_ng3 lab=ng3}
C {devices/lab_pin.sym} 1860 -1230 0 0 {name=p39_vddh lab=vddh}
C {devices/lab_pin.sym} 1860 -1200 0 0 {name=p39_vddh lab=vddh}
C {sg13g2_pr/sg13_hv_pmos.sym} 2080 -1200 0 0 {name=NG4Q w=100u l=0.5u ng=1 m=2 model=sg13_hv_pmos}
C {devices/lab_pin.sym} 2100 -1170 0 0 {name=p40_ngf lab=ngf}
C {devices/lab_pin.sym} 2060 -1200 0 0 {name=p40_uvok lab=uvok}
C {devices/lab_pin.sym} 2100 -1230 0 0 {name=p40_vddh lab=vddh}
C {devices/lab_pin.sym} 2100 -1200 0 0 {name=p40_vddh lab=vddh}
C {sg13g2_pr/sg13_hv_nmos.sym} 400 -1400 0 0 {name=NG4N w=100u l=0.6u ng=1 m=2 model=sg13_hv_nmos}
C {devices/lab_pin.sym} 420 -1430 0 0 {name=p41_ngf lab=ngf}
C {devices/lab_pin.sym} 380 -1400 0 0 {name=p41_ng3 lab=ng3}
C {devices/lab_pin.sym} 420 -1370 0 0 {name=p41_ngd lab=ngd}
C {devices/lab_pin.sym} 420 -1400 0 0 {name=p41_vss lab=vss}
C {sg13g2_pr/sg13_hv_nmos.sym} 640 -1400 0 0 {name=NG4M w=100u l=0.6u ng=1 m=2 model=sg13_hv_nmos}
C {devices/lab_pin.sym} 660 -1430 0 0 {name=p42_ngd lab=ngd}
C {devices/lab_pin.sym} 620 -1400 0 0 {name=p42_uvok lab=uvok}
C {devices/lab_pin.sym} 660 -1370 0 0 {name=p42_vss lab=vss}
C {devices/lab_pin.sym} 660 -1400 0 0 {name=p42_vss lab=vss}
C {sg13g2_pr/sg13_hv_nmos.sym} 880 -1400 0 0 {name=ONM w=20u l=0.6u ng=1 m=60 model=sg13_hv_nmos}
C {devices/lab_pin.sym} 900 -1430 0 0 {name=p43_out lab=out}
C {devices/lab_pin.sym} 860 -1400 0 0 {name=p43_ngf lab=ngf}
C {devices/lab_pin.sym} 900 -1370 0 0 {name=p43_vsn lab=vsn}
C {devices/lab_pin.sym} 900 -1400 0 0 {name=p43_vss lab=vss}
C {sg13g2_pr/sg13_hv_nmos.sym} 1120 -1400 0 0 {name=CLM w=120u l=0.6u ng=1 m=1 model=sg13_hv_nmos}
C {devices/lab_pin.sym} 1140 -1430 0 0 {name=p44_out lab=out}
C {devices/lab_pin.sym} 1100 -1400 0 0 {name=p44_u lab=u}
C {devices/lab_pin.sym} 1140 -1370 0 0 {name=p44_vss lab=vss}
C {devices/lab_pin.sym} 1140 -1400 0 0 {name=p44_vss lab=vss}
C {sg13g2_pr/sg13_hv_pmos.sym} 1360 -1400 0 0 {name=UHP1 w=4u l=2u ng=1 m=1 model=sg13_hv_pmos}
C {devices/lab_pin.sym} 1380 -1370 0 0 {name=p45_uref lab=uref}
C {devices/lab_pin.sym} 1340 -1400 0 0 {name=p45_uref lab=uref}
C {devices/lab_pin.sym} 1380 -1430 0 0 {name=p45_vddh lab=vddh}
C {devices/lab_pin.sym} 1380 -1400 0 0 {name=p45_vddh lab=vddh}
C {sg13g2_pr/sg13_hv_nmos.sym} 1600 -1400 0 0 {name=UHN w=20u l=0.6u ng=1 m=1 model=sg13_hv_nmos}
C {devices/lab_pin.sym} 1620 -1430 0 0 {name=p46_urefn lab=urefn}
C {devices/lab_pin.sym} 1580 -1400 0 0 {name=p46_urefn lab=urefn}
C {devices/lab_pin.sym} 1620 -1370 0 0 {name=p46_vss lab=vss}
C {devices/lab_pin.sym} 1620 -1400 0 0 {name=p46_vss lab=vss}
C {sg13g2_pr/sg13_hv_pmos.sym} 1840 -1400 0 0 {name=UHP2 w=4u l=2u ng=1 m=1 model=sg13_hv_pmos}
C {devices/lab_pin.sym} 1860 -1370 0 0 {name=p47_uhq lab=uhq}
C {devices/lab_pin.sym} 1820 -1400 0 0 {name=p47_uref lab=uref}
C {devices/lab_pin.sym} 1860 -1430 0 0 {name=p47_vddh lab=vddh}
C {devices/lab_pin.sym} 1860 -1400 0 0 {name=p47_vddh lab=vddh}
C {sg13g2_pr/sg13_hv_pmos.sym} 2080 -1400 0 0 {name=UHK w=0.3u l=20u ng=1 m=1 model=sg13_hv_pmos}
C {devices/lab_pin.sym} 2100 -1370 0 0 {name=p48_uhq lab=uhq}
C {devices/lab_pin.sym} 2060 -1400 0 0 {name=p48_vss lab=vss}
C {devices/lab_pin.sym} 2100 -1430 0 0 {name=p48_vddh lab=vddh}
C {devices/lab_pin.sym} 2100 -1400 0 0 {name=p48_vddh lab=vddh}
C {sg13g2_pr/sg13_hv_nmos.sym} 400 -1600 0 0 {name=UHNA w=4.4u l=3u ng=1 m=1 model=sg13_hv_nmos}
C {devices/lab_pin.sym} 420 -1630 0 0 {name=p49_uhq lab=uhq}
C {devices/lab_pin.sym} 380 -1600 0 0 {name=p49_uht lab=uht}
C {devices/lab_pin.sym} 420 -1570 0 0 {name=p49_vss lab=vss}
C {devices/lab_pin.sym} 420 -1600 0 0 {name=p49_vss lab=vss}
C {sg13g2_pr/sg13_hv_pmos.sym} 640 -1600 0 0 {name=UHP3 w=0.3u l=16u ng=1 m=1 model=sg13_hv_pmos}
C {devices/lab_pin.sym} 660 -1570 0 0 {name=p50_uhq lab=uhq}
C {devices/lab_pin.sym} 620 -1600 0 0 {name=p50_uhqb lab=uhqb}
C {devices/lab_pin.sym} 660 -1630 0 0 {name=p50_vddh lab=vddh}
C {devices/lab_pin.sym} 660 -1600 0 0 {name=p50_vddh lab=vddh}
C {sg13g2_pr/sg13_hv_pmos.sym} 880 -1600 0 0 {name=UH1P w=2u l=0.6u ng=1 m=1 model=sg13_hv_pmos}
C {devices/lab_pin.sym} 900 -1570 0 0 {name=p51_uhqb lab=uhqb}
C {devices/lab_pin.sym} 860 -1600 0 0 {name=p51_uhq lab=uhq}
C {devices/lab_pin.sym} 900 -1630 0 0 {name=p51_vddh lab=vddh}
C {devices/lab_pin.sym} 900 -1600 0 0 {name=p51_vddh lab=vddh}
C {sg13g2_pr/sg13_hv_nmos.sym} 1120 -1600 0 0 {name=UH1N w=2u l=0.6u ng=1 m=1 model=sg13_hv_nmos}
C {devices/lab_pin.sym} 1140 -1630 0 0 {name=p52_uhqb lab=uhqb}
C {devices/lab_pin.sym} 1100 -1600 0 0 {name=p52_uhq lab=uhq}
C {devices/lab_pin.sym} 1140 -1570 0 0 {name=p52_vss lab=vss}
C {devices/lab_pin.sym} 1140 -1600 0 0 {name=p52_vss lab=vss}
C {sg13g2_pr/sg13_hv_pmos.sym} 1360 -1600 0 0 {name=ULP2 w=1.2u l=2u ng=1 m=1 model=sg13_hv_pmos}
C {devices/lab_pin.sym} 1380 -1570 0 0 {name=p53_ulq lab=ulq}
C {devices/lab_pin.sym} 1340 -1600 0 0 {name=p53_uref lab=uref}
C {devices/lab_pin.sym} 1380 -1630 0 0 {name=p53_vddh lab=vddh}
C {devices/lab_pin.sym} 1380 -1600 0 0 {name=p53_vddh lab=vddh}
C {sg13g2_pr/sg13_hv_nmos.sym} 1600 -1600 0 0 {name=ULNA w=1.1u l=2.4u ng=1 m=1 model=sg13_hv_nmos}
C {devices/lab_pin.sym} 1620 -1630 0 0 {name=p54_ulq lab=ulq}
C {devices/lab_pin.sym} 1580 -1600 0 0 {name=p54_vddl lab=vddl}
C {devices/lab_pin.sym} 1620 -1570 0 0 {name=p54_vss lab=vss}
C {devices/lab_pin.sym} 1620 -1600 0 0 {name=p54_vss lab=vss}
C {sg13g2_pr/sg13_hv_nmos.sym} 1840 -1600 0 0 {name=ULNH w=1.8u l=2.4u ng=1 m=1 model=sg13_hv_nmos}
C {devices/lab_pin.sym} 1860 -1630 0 0 {name=p55_ulq lab=ulq}
C {devices/lab_pin.sym} 1820 -1600 0 0 {name=p55_ulqb lab=ulqb}
C {devices/lab_pin.sym} 1860 -1570 0 0 {name=p55_vss lab=vss}
C {devices/lab_pin.sym} 1860 -1600 0 0 {name=p55_vss lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 2080 -1600 0 0 {name=ULD1 w=10u l=0.5u ng=1 m=1 model=sg13_lv_nmos}
C {devices/lab_pin.sym} 2100 -1630 0 0 {name=p56_ulq lab=ulq}
C {devices/lab_pin.sym} 2060 -1600 0 0 {name=p56_ulq lab=ulq}
C {devices/lab_pin.sym} 2100 -1570 0 0 {name=p56_ulqd lab=ulqd}
C {devices/lab_pin.sym} 2100 -1600 0 0 {name=p56_vss lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 400 -1800 0 0 {name=ULD2 w=10u l=0.5u ng=1 m=1 model=sg13_lv_nmos}
C {devices/lab_pin.sym} 420 -1830 0 0 {name=p57_ulqd lab=ulqd}
C {devices/lab_pin.sym} 380 -1800 0 0 {name=p57_ulqd lab=ulqd}
C {devices/lab_pin.sym} 420 -1770 0 0 {name=p57_ulqe lab=ulqe}
C {devices/lab_pin.sym} 420 -1800 0 0 {name=p57_vss lab=vss}
C {sg13g2_pr/sg13_lv_nmos.sym} 640 -1800 0 0 {name=ULD3 w=10u l=0.5u ng=1 m=1 model=sg13_lv_nmos}
C {devices/lab_pin.sym} 660 -1830 0 0 {name=p58_ulqe lab=ulqe}
C {devices/lab_pin.sym} 620 -1800 0 0 {name=p58_ulqe lab=ulqe}
C {devices/lab_pin.sym} 660 -1770 0 0 {name=p58_vss lab=vss}
C {devices/lab_pin.sym} 660 -1800 0 0 {name=p58_vss lab=vss}
C {sg13g2_pr/sg13_lv_pmos.sym} 880 -1800 0 0 {name=UL1P w=2u l=0.13u ng=1 m=1 model=sg13_lv_pmos}
C {devices/lab_pin.sym} 900 -1770 0 0 {name=p59_ulqb lab=ulqb}
C {devices/lab_pin.sym} 860 -1800 0 0 {name=p59_ulq lab=ulq}
C {devices/lab_pin.sym} 900 -1830 0 0 {name=p59_vddl lab=vddl}
C {devices/lab_pin.sym} 900 -1800 0 0 {name=p59_vddl lab=vddl}
C {sg13g2_pr/sg13_lv_nmos.sym} 1120 -1800 0 0 {name=UL1N w=1u l=0.13u ng=1 m=1 model=sg13_lv_nmos}
C {devices/lab_pin.sym} 1140 -1830 0 0 {name=p60_ulqb lab=ulqb}
C {devices/lab_pin.sym} 1100 -1800 0 0 {name=p60_ulq lab=ulq}
C {devices/lab_pin.sym} 1140 -1770 0 0 {name=p60_vss lab=vss}
C {devices/lab_pin.sym} 1140 -1800 0 0 {name=p60_vss lab=vss}
C {sg13g2_pr/sg13_hv_nmos.sym} 1360 -1800 0 0 {name=ULH w=4u l=0.6u ng=1 m=1 model=sg13_hv_nmos}
C {devices/lab_pin.sym} 1380 -1830 0 0 {name=p61_ulh lab=ulh}
C {devices/lab_pin.sym} 1340 -1800 0 0 {name=p61_ulqb lab=ulqb}
C {devices/lab_pin.sym} 1380 -1770 0 0 {name=p61_vss lab=vss}
C {devices/lab_pin.sym} 1380 -1800 0 0 {name=p61_vss lab=vss}
C {sg13g2_pr/sg13_hv_pmos.sym} 1600 -1800 0 0 {name=ULHP w=0.5u l=20u ng=1 m=1 model=sg13_hv_pmos}
C {devices/lab_pin.sym} 1620 -1770 0 0 {name=p62_ulh lab=ulh}
C {devices/lab_pin.sym} 1580 -1800 0 0 {name=p62_vss lab=vss}
C {devices/lab_pin.sym} 1620 -1830 0 0 {name=p62_vddh lab=vddh}
C {devices/lab_pin.sym} 1620 -1800 0 0 {name=p62_vddh lab=vddh}
C {sg13g2_pr/sg13_hv_pmos.sym} 1840 -1800 0 0 {name=ULHCP w=2u l=0.6u ng=1 m=1 model=sg13_hv_pmos}
C {devices/lab_pin.sym} 1860 -1770 0 0 {name=p63_ulhc lab=ulhc}
C {devices/lab_pin.sym} 1820 -1800 0 0 {name=p63_ulh lab=ulh}
C {devices/lab_pin.sym} 1860 -1830 0 0 {name=p63_vddh lab=vddh}
C {devices/lab_pin.sym} 1860 -1800 0 0 {name=p63_vddh lab=vddh}
C {sg13g2_pr/sg13_hv_nmos.sym} 2080 -1800 0 0 {name=ULHCN w=2u l=0.6u ng=1 m=1 model=sg13_hv_nmos}
C {devices/lab_pin.sym} 2100 -1830 0 0 {name=p64_ulhc lab=ulhc}
C {devices/lab_pin.sym} 2060 -1800 0 0 {name=p64_ulh lab=ulh}
C {devices/lab_pin.sym} 2100 -1770 0 0 {name=p64_vss lab=vss}
C {devices/lab_pin.sym} 2100 -1800 0 0 {name=p64_vss lab=vss}
C {sg13g2_pr/sg13_hv_pmos.sym} 400 -2000 0 0 {name=UNDP w=20u l=0.6u ng=1 m=1 model=sg13_hv_pmos}
C {devices/lab_pin.sym} 420 -1970 0 0 {name=p65_u lab=u}
C {devices/lab_pin.sym} 380 -2000 0 0 {name=p65_uhqb lab=uhqb}
C {devices/lab_pin.sym} 420 -2030 0 0 {name=p65_vddh lab=vddh}
C {devices/lab_pin.sym} 420 -2000 0 0 {name=p65_vddh lab=vddh}
C {sg13g2_pr/sg13_hv_pmos.sym} 640 -2000 0 0 {name=UNDQ w=20u l=0.6u ng=1 m=1 model=sg13_hv_pmos}
C {devices/lab_pin.sym} 660 -1970 0 0 {name=p66_u lab=u}
C {devices/lab_pin.sym} 620 -2000 0 0 {name=p66_ulhc lab=ulhc}
C {devices/lab_pin.sym} 660 -2030 0 0 {name=p66_vddh lab=vddh}
C {devices/lab_pin.sym} 660 -2000 0 0 {name=p66_vddh lab=vddh}
C {sg13g2_pr/sg13_hv_nmos.sym} 880 -2000 0 0 {name=UNDN w=10u l=0.6u ng=1 m=1 model=sg13_hv_nmos}
C {devices/lab_pin.sym} 900 -2030 0 0 {name=p67_u lab=u}
C {devices/lab_pin.sym} 860 -2000 0 0 {name=p67_uhqb lab=uhqb}
C {devices/lab_pin.sym} 900 -1970 0 0 {name=p67_ud lab=ud}
C {devices/lab_pin.sym} 900 -2000 0 0 {name=p67_vss lab=vss}
C {sg13g2_pr/sg13_hv_nmos.sym} 1120 -2000 0 0 {name=UNDM w=10u l=0.6u ng=1 m=1 model=sg13_hv_nmos}
C {devices/lab_pin.sym} 1140 -2030 0 0 {name=p68_ud lab=ud}
C {devices/lab_pin.sym} 1100 -2000 0 0 {name=p68_ulhc lab=ulhc}
C {devices/lab_pin.sym} 1140 -1970 0 0 {name=p68_vss lab=vss}
C {devices/lab_pin.sym} 1140 -2000 0 0 {name=p68_vss lab=vss}
C {sg13g2_pr/sg13_hv_pmos.sym} 1360 -2000 0 0 {name=UVKP w=20u l=0.6u ng=1 m=1 model=sg13_hv_pmos}
C {devices/lab_pin.sym} 1380 -1970 0 0 {name=p69_uvok lab=uvok}
C {devices/lab_pin.sym} 1340 -2000 0 0 {name=p69_u lab=u}
C {devices/lab_pin.sym} 1380 -2030 0 0 {name=p69_vddh lab=vddh}
C {devices/lab_pin.sym} 1380 -2000 0 0 {name=p69_vddh lab=vddh}
C {sg13g2_pr/sg13_hv_nmos.sym} 1600 -2000 0 0 {name=UVKN w=10u l=0.6u ng=1 m=1 model=sg13_hv_nmos}
C {devices/lab_pin.sym} 1620 -2030 0 0 {name=p70_uvok lab=uvok}
C {devices/lab_pin.sym} 1580 -2000 0 0 {name=p70_u lab=u}
C {devices/lab_pin.sym} 1620 -1970 0 0 {name=p70_vss lab=vss}
C {devices/lab_pin.sym} 1620 -2000 0 0 {name=p70_vss lab=vss}
C {devices/res.sym} 1840 -2000 0 0 {name=RUH0 value=220k m=1}
C {devices/lab_pin.sym} 1840 -2030 0 0 {name=p71_uref lab=uref}
C {devices/lab_pin.sym} 1840 -1970 0 0 {name=p71_urefn lab=urefn}
C {devices/res.sym} 2080 -2000 0 0 {name=RUHK value=10meg m=1}
C {devices/lab_pin.sym} 2080 -2030 0 0 {name=p72_uhqb lab=uhqb}
C {devices/lab_pin.sym} 2080 -1970 0 0 {name=p72_vss lab=vss}
C {devices/res.sym} 400 -2200 0 0 {name=RUH1 value=1.8meg m=1}
C {devices/lab_pin.sym} 400 -2230 0 0 {name=p73_vddh lab=vddh}
C {devices/lab_pin.sym} 400 -2170 0 0 {name=p73_uht lab=uht}
C {devices/res.sym} 640 -2200 0 0 {name=RUH2 value=1meg m=1}
C {devices/lab_pin.sym} 640 -2230 0 0 {name=p74_uht lab=uht}
C {devices/lab_pin.sym} 640 -2170 0 0 {name=p74_vss lab=vss}
C {devices/vsource.sym} 880 -2200 0 0 {name=VSP value=0}
C {devices/lab_pin.sym} 880 -2230 0 0 {name=p75_vddh lab=vddh}
C {devices/lab_pin.sym} 880 -2170 0 0 {name=p75_vhp lab=vhp}
C {devices/vsource.sym} 1120 -2200 0 0 {name=VSN value=0}
C {devices/lab_pin.sym} 1120 -2230 0 0 {name=p76_vsn lab=vsn}
C {devices/lab_pin.sym} 1120 -2170 0 0 {name=p76_vss lab=vss}
