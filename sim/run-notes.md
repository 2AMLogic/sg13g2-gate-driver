# Gate-driver run notes

## Why the 04:31:41 ramp records are being replaced

Review of PR 15 showed that the VDDL release voltage and the ramp stress
peaks change with the maximum step and the integration method. At VDDL = 0
both level-shifter inputs are low, so the latch `a`/`b` holds whatever state
it has. The operating point found the unstable a = b balance and round-off
then chose the side. A latch that started high let OUT follow the detector.
One that started low delayed OUT until the shifter flipped. Both states are
physically possible, so this is a design defect as well as a bench defect.

The benches now preset each state, use 25 ns gear steps and record the
detector trip separately from OUT release. `tools/ramp_convergence.py`
defines the solver comparison. Treat the release, hysteresis and stress
values in the 04:31:41 ramp records as dependent on solver settings.

## Replacement evidence, 2027-01-02 UTC

The [P45 summary](p45-summary.md) uses the 04:31:41 switching and threshold
runs and the 04:37:14 IQ and absent-rail runs. Each record names the earlier
record it supersedes. For each switching and threshold stimulus the same
trace now supplies the measurements and stress table. These tables also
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
stress count as failures. Other solver errors are listed in the records.
The large stack-node excursions on the ramps remain **open stress failures**.
There is no timestep-convergence evidence that would justify dismissing them.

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
Ramp traces are scored on the fleet instead, so they are never copied back.
