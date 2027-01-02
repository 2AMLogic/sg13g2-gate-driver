# Gate-driver run notes

## Assertion clock corrected, 2027-01-02 UTC

The sequence scorer treated a rail as undervoltage only 2 mV below its
falling threshold. At 1 V/ms that started the UVL.10 clock and the UVL.8
window 2 µs late, four times the 500 ns limit. An output 1.9 µs late would
have read 0 ns and passed. The clock now starts at the exact stored threshold,
interpolated between solver samples. A 0.1 mV guard remains on the rising
threshold only. Stored thresholds are rounded to 0.1 mV, so a delay at
1 V/ms carries up to 50 ns of error.

New records supersede all 30 `pwr_*` grids, twelve of them at
1 V/ms. The circuit and decks are unchanged. Stress results, UVL.7 and UVL.11
readings equal the superseded ones exactly. When one rail falls alone at
1 V/ms, OUT is low within 54.7 ns of the threshold at all 45 points
(`pwr_lfirst_ms_hi7`, fs, −40 °C, 2.85 V). When both fall together the delay is
21.4–61.2 µs, where the superseded records gave 18.4–58.6 µs. No grade changed.
At 1 V/µs the largest delay moves from 431 to 436 ns.

Only `traces.sequence` and its helper changed. The switching, ramp,
absent-rail, step and hold records keep their grades. `SAME_SCORING` in
`harness/fleet.py` names their earlier scoring hashes.

The [sequence comparison](sequence-convergence.md) repeats 20 points of the
sequence, step and hold benches with trapezoidal integration and with tighter
Gear settings. All 40 extra runs completed. The functional
grades agree everywhere and SOA.1 passes in every run, at most 3.2861 V. Stress
grades differ at two points, where only the trapezoidal run fails: SOA.5 and
SOA.7 in `pwr_lfirst_ms_hi` at ff, 125 °C, 3.15 V (3.399 and 0.338 V against
3.218 and 0.097 V) and SOA.7 in `pwr_both_ms_hi` at fs, 125 °C, 3.15 V (0.362
against 0.125 V). Both Gear runs agree within 0.4 mV there. The cause of the
trapezoidal peaks is not established, so these two grades stay open.

## Redesign for SOA.1, latch release and sequencing, 2027-01-02 UTC

The records of this pass supersede every earlier gate-driver grid. They use
a new netlist, so none of the older values carry over.

**Cause of the SOA.1 failures.** With 2 nH in each lead the superseded
`sw_full_l2` record has 121 SOA.1 violations at the five 27 °C, 3.15 V
points. The worst is 3.387 V on `xuvkp` VGS at ff. They all follow the on-die
supply, which reaches 3.385 V relative to die ground there. The output NMOS
gate rose in about 0.5 ns. The load current then decayed through the leads
and lifted die ground by more than 1 V, which the record shows as IN at
−1.109 V relative to die ground. The supply pair then rang above its source.
Lower drive alone did not remove this. The new final gate drivers limit
the turn-on slew with a resistor and leave turn-off fast, and a small
series resistor in each output leg damps the ring. An earlier trial with
strong predrivers added short supply spikes of its own, so those stages are
now smaller and a damped on-die capacitor carries their edges.

**Latch.** The shifter latch held whatever state VDDL = 0 left in it. `LSR`
now resets it while either rail is undervoltage. Both forced states run on
both VDDL ramps at all 45 points.

**Bench corrections.** The first latch preset used a piecewise-linear control
source. Starting high, ngspice stopped with "Timestep too small" at its 2 µs
corner at every point of a 15-point trial. The preset now decays smoothly.
Several first records of this pass are superseded for bench reasons:

- `hold_5ma` stopped at 29 points with the ramp solver settings. It now uses
  the inductive switching settings, like the `step_*` and `pwr_*` benches.
- `step_vddl_*` ramped VDDH as well, and the scorer takes the rail with the
  larger swing as the stepped one. VDDH is now constant in those two benches.
  The next record of each has the right data but the wrong claim text, so a
  third one corrects the claim. The same applies to `hold_5ma`.
- `pwr_*_ms_*` ran at the default `trtol`. At ss, −40 °C, 3.15 V,
  `pwr_lfirst_ms_lo` then read 3.668 V on `xpg3n` VDS. With `trtol=1` it reads
  3.500 V, and the largest peak moves to `xng4n` at 3.504 V. `trtol=0.3`
  changes that by 0.4 mV. Tightening `chgtol` alone did not expose the error.
  Some runs also stopped on `V(inb)`. All 12 benches now use `trtol=1`.
  The same trial on `pwr_lfirst_us_lo` at sf, −40 °C, 3.15 V moves its largest
  peak by 2.5 mV and changes no verdict, so the 1 V/µs benches keep the default.

These trials are single-point diagnostics and have no records of their own.
The recorded [sequence comparison](sequence-convergence.md) came later.

**Both rails falling at 1 V/ms.** With IN high, OUT falls 21–61 µs after VDDL
passes the threshold of its matching ramp, so UVL.8 and UVL.10 miss at all 45
points. That ramp holds VDDH constant. Here VDDH has already dropped by about
0.4 V when VDDL trips, and the VDDL threshold moves with VDDH by 0.07–0.10 V/V
over the three supplies of the ramp records. That slope alone predicts
delays 4–12 % shorter than measured. At 1 V/µs the same shift costs well under 0.1 µs.

**Fleet runs.** The grids ran on the Spot batch fleet and import scored JSON
through `--results`. Record wall times measure import. `chain` jobs repeat
the four matching ramps before the benches that need their thresholds.
Several submissions waited out or were refused the shared vCPU budget and
were submitted again.

## Switching at the §2 maximum step, 2027-01-02 UTC

The four new switching records supersede the 07:22 and 07:24 grids.
Those grids used `tran 0.1n 3.01u 0 1n`. The first argument sets the
print interval. The final argument allowed a solver step ten times the
[§2 maximum](../spec/target-spec.md#2-verification-conditions), so those
results are diagnostic only. Both input swings now use `100p` as the
final argument with and without the 2 nH leads. All runs used ngspice 47
with one thread per deck, IHP v0.3.0, Python 3.12.3 and NumPy 2.2.6.

With only the ceiling changed, a full-swing 2 nH Gear trial at fs,
125 °C, 3.15 V stopped at 114 ns on `evddh#branch`. The ideal voltage
followers drove only capacitors, leaving nearly zero branch current on
flat sections of the waveform. Each replica now has its own 1 mA DC load
to give the branch-current convergence test a nonzero reference. Only
the ideal followers supply this current. The DUT, lead network, applied
waveforms and off-leg integration windows are unchanged. The 0 nH
benches have no replica loads.

The 0 nH grids used the scored JSON import path. The 2 nH grids used
the local CLI. Both paths write the simulator version, source commit
and portable deck and scoring hashes to each point. The 0 nH record
wall times measure import. The point times measure simulation.
At ff, −40 °C, 3.15 V, the full and logic-limit falling dead-times
are 508.865 and 508.856 ps. Both falling charges round to 0.1604 pC.
The logic-limit rising delay reaches 20.487 ns at ss, −40 °C, 2.85 V.

The [solver comparison](current-convergence.md) uses the new grids
as baselines. It also checks the proposed SOA.5 limit for `xul1n` VDS
at ff, −40 °C, 3.15 V and SOA.3 for `xopm` VGD at ss, −40 °C, 3.00 V.
Independent replays of the earlier 1 ns decks disagreed on these two
individual grades. The table shows the range over completed runs for
each swing. An early stop is unevaluable and contributes no peak.
The full-swing 2 nH trapezoidal trials at 75 ps include ngspice
timestep failures and runs stopped externally after five minutes.
The comparison distinguishes these cases and retains the 100 ps
trapezoidal checks at the baseline tolerances.

## Previous switching and backfeed corrections, 2027-01-02 UTC

The 07:22 inductive and 07:24 direct runs replace the 04:31 switching
grids. All 180 points completed, including the earlier timeout. The
07:28 absent-rail grids replace the intermediate 07:22 Gear runs.
These local runs used ngspice 47 with one thread, IHP v0.3.0, Python
3.12.3 and NumPy 2.2.6. The records link to their predecessors.
The [previous solver comparison](https://github.com/2AMLogic/sg13g2-gate-driver/blob/28d960fc5668635cfab73d40ce4820ef1649dcf5/sim/current-convergence.md)
included 41 grid points and 183 additional cases. Sixteen additional inductive cases stopped
early. No partial trace contributes a peak or grade.

At ff, −40 °C, 3.15 V the old 0 nH logic-limit VSP samples alternated
in sign throughout the quiet interval. Integrating only the positive
samples counted numerical ringing as charge. With tighter charge control
both signed Gear extrema 100–400 ns after the falling edge are
0.538307 pA to six digits. The full 500 ns integral falls from
9.413 to 0.16044 pC for logic-limit and from 9.451 to 0.16044 pC for full swing.
Across both swings and solver settings the falling dead-time there is
508.87–508.93 ps. At sf, −40 °C, 3.15 V the logic-limit falling peak
falls from 4.003 to 0.875 mA. A preliminary 0 nH trial with trtol 1
stalled at 13 full-swing points and was discarded.

With 2 nH on all three leads, the isolated probes described in the
[bench notes](README.md) resolve ringing around the proposed OUT limit.
At fs, 125 °C, 3.15 V the full-swing peak spans 3.297912–3.298869 V
over seven runs. At ff, −40 °C, 3.15 V every completed run exceeds 3.30 V.

With VDDH absent at fs, 27 °C, 2.85 V, alternating current through VH
inflated the earlier mean magnitude to 1.6502 µA. At 1 ns Gear the
corrected value is 0.372 pA. The coarser damped trapezoidal run still
shows ripple at 1.681 pA. Both 500 ps runs give about 0.371 pA.
The intermediate behavioral sources produced negative magnitudes in
two comparison runs. The final grids take the absolute value of each
saved sample before averaging. The largest graded mean, 1.129 nA,
includes a settling tail on IN at ff, 125 °C, 3.15 V.

## Replacement UVLO and absent-rail runs, 2027-01-02 UTC

Review of PR 15 showed that the VDDL release voltage and the ramp stress
peaks change with the maximum step and the integration method. At VDDL = 0
both level-shifter inputs are low, so the latch `a`/`b` holds whatever state
it has. The operating point found the unstable a = b balance and round-off
then chose the side. A latch that started high let OUT follow the detector.
One that started low delayed OUT until the shifter flipped. Both states are
physically possible, so this is a design defect as well as a bench defect.

The six new ramp benches record the detector and OUT separately. They use
the two latch presets for VDDL and start VDDH at zero for the other two
ramps. Isolated capacitive probes control the transient step around the
edges. The [P45 summary](p45-summary.md) retains the 06:38 ramp records.
The superseded 06:41 absent-rail records moved the settled-current
windows off the IN edges. The corrections above retain those windows.

All nine grids ran locally from a Git archive of `938b312` with the
pinned PDK, ngspice 47 and NumPy 2.6.0. The two earlier fleet shards
with unknown PDK versions were excluded. The records import scored JSON
through `--results`. Their timestamps and wall times measure import.
Per-point `seconds` measure simulation, and `scoring` identifies the
source commit, deck and scoring inputs. A dirty recording tree includes
the earlier bundles written during the same pass.

The [solver comparison](ramp-convergence.md) covers full 1 V/ms ramps.
The original 250 ns trapezoidal records included 26.1 V VGD on `xbbp3`.
The intermediate 25 ns Gear run understated `xuh1n` VDS at fs, 125 °C,
3.15 V. Both methods now resolve about 3.425 V there, a proposed SOA.5
failure. The largest VDDL peak is 3.470 V at ss, −40 °C, 3.15 V.
On VDDH the limiting stress is forward bias on `xlsp2`, which exceeds
0.30 V at all three cold ss points for both input levels.

A preliminary comparison at a 4 µs ceiling and trtol 0.2 stopped early
on `uvl_07_on` at ss, −40 °C, 2.85 V and on several unpreset starts.
That setting was dropped for every bench. Free starts also stalled with
plain trapezoidal integration at fs, 125 °C, 3.15 V. Only the unpreset
diagnostics use slight trapezoidal damping (`xmu=0.49`). The reported
comparisons of defined starts use unmodified Gear and trapezoidal methods.
The CSV records the source commit for each simulation. The checker
requires every planned run, including the free starts. All 48 free starts
followed the low-preset path in this comparison. They cannot establish a
power-up guarantee for the undriven latch.

## Switching and IQ evidence, 2027-01-02 UTC

The summary retains the 04:37:14 IQ run. The following notes describe
the earlier 04:31:41 switching runs.
Each replacement record names the earlier record it supersedes. The same
trace supplies the measurements and stress table for each switching and
threshold stimulus. These tables also
supersede the historical standalone `*_soa` runs. This includes both input
swings with 2 nH in all three paths. The historical 2 nH labels are wrong
about OUT, and their “ratified” §1 excursion labels should read **proposed**.

The runs used the local harness in two phases, capturing ngspice output
with frozen inputs, then scoring those files and writing records. They
started on a modified `213ae96` worktree. The record hashes and frozen
files identify the exact inputs. Each composed deck was checked against
the final harness before writing its record. The `sf` switching and ramp
points ran in a separate worker pool. The [reproduction commands](README.md)
use the ordinary single-invocation path.

The `sw_full_l2` run at `fs_-40c_3.15v` advanced only to about 7.60 ns by
316 s wall time. It was stopped after exceeding the normal 300 s limit
(exit −15). There was no complete waveform. The affected measurements and
stress counted as failures in that run. Other solver errors are listed in the records.

## Why the earlier logic-limit run reported 447 mA

The [frozen logic-limit bench](sw_lim_l2/corners/20270102-034603-6fc8d9a/frozen/)
was replayed at `mos_ff`, −40 °C, 3.15/1.32 V with ngspice 47 and the pinned models.
With only VDDH and GND inductors, the historical window reproduced
735.953 pC and 446.888 mA. The PMOS switched back on during ringing.
The sampled |VGS| crossed down through 0.40 V near 2.50482 µs, up again
near 2.51507 µs, and down again near 2.51785 µs. At 2.517369 µs, the
positive VSP peak, PMOS VGS was −2.964 V and NMOS VGS was +8.61 mV.
Thus the large off-leg current includes a second PMOS turn-on. The peak
alone does not demonstrate simultaneous channel conduction.

For the control, replace `VCL out cl 0` with `LOUT out load 2n` and
`VCL load cl 0` in a scratch copy. Retain all original probes. Save
`time`, `v(pg)`, `v(vhp)`, `v(ngf)`, `v(vsn)` and `i(vsp)` via
`wrdata` after the transient. The table uses the corrected midpoint
window and positive-current integral on both traces.

| OUT lead | PMOS turn-ons after turn-off in falling half-cycle | VSP peak | Charge |
|---|---:|---:|---:|
| Direct | 1 | 446.89 mA | 734.77 pC |
| 2 nH | 0 | 2.143 mA | 4.044 pC |

This is a one-point control. The new P45 bench also removes the old
behavioral probes and measures directly from the trace. Its values are
in the [point table](p45-points.csv). Inductive ST readings are diagnostic.
The corrected circuit still fails excursion and device stress checks.

## Older snapshots without a matching record

The original commit contains 39 unmatched snapshots dated 2027-01-02.
One is `uvh_hi` at 02:50:33. Two sets of 19 at 03:08 and 03:27 cover
the twelve gate-driver benches, six standalone stress benches and `probe`.
Neither a completed record nor a diagnostic log for these attempts is in
the original commit. Their individual causes cannot be recovered from the
snapshots. They are preserved for provenance and excluded from grading.

The [batch note on PR 15](https://github.com/2AMLogic/sg13g2-gate-driver/pull/15#issuecomment-8298737842)
reports a separate 900 s output-copy timeout on `uvh_hi_soa`. No matching
public klayout-tools issue existed then. The gap is now filed as
[klayout-tools#12637](https://github.com/2AMLogic/klayout-tools/issues/12637).
Scoring on the simulation host avoids transferring raw ramp traces.
