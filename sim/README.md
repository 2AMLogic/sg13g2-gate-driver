# sim

Testbenches and PVT corner results (ngspice). `harness/` is the sim harness
(see [harness/README.md](harness/README.md)). `smoke/` is a single-point
harness bring-up bench, not the gate driver and not PVT coverage.

## Gate-driver evidence (part of issue #3)

[Summary](p45-summary.md) · [Point table](p45-points.csv) ·
[Switching and backfeed convergence](current-convergence.md) ·
[Ramp convergence](ramp-convergence.md) · [Run notes and ringing diagnosis](run-notes.md)

The renderer embeds [the netlisted schematic](../design/gate_driver.spice)
in each flat bench. The five `mos_*` corners apply to both MOS libraries.
Each runs at −40, 27 and 125 °C with VDDH/VDDL pairs 2.85/1.08, 3.00/1.20
and 3.15/1.32 V. For ramps these are endpoints. An absent rail stays at
zero. The four ideal UVLO resistors have no variation.

| Bench | Stimulus and coverage |
|---|---|
| `sw_full_l0`, `sw_lim_l0` | Full and 0.3–0.7 VDDL input swings at 1 MHz, 1 nF, 0 nH. TIM.1–4, DT.1, ST.1–2, DRV.1–2 at 27 °C and proposed §1 excursion. |
| `sw_full_l2`, `sw_lim_l2` | 2 nH each in OUT, VDDH and GND, 20 mΩ in each rail lead, 100 nF board decoupling with 1 nH ESL at the ideal supply. Current and charge are diagnostic. |
| `iq` | OUT open, IN low then high, 20 µs settling. Both rails graded at 27 °C only. |
| `uvh_hi`, `uvh_lo` | VDDH up/down at 1 V/ms with IN at VDDL and 0.7 VDDL, respectively. Both are high inputs. |
| `uvl_track`, `uvl_07` | VDDL up/down at 1 V/ms, IN at VDDL(t) and 0.7 VDDL(t). The level shifter starts low (`a` at VDDH, `b` at 0). |
| `uvl_track_on`, `uvl_07_on` | The same ramps with the level shifter starting high. |
| `seq_vddl_absent_toggle`, `seq_vddl_absent_hi` | VDDL absent, VDDH cycles at 1 V/µs. IN toggles 0–1.32 V or stays at 1.32 V. |
| `seq_vddh_absent_toggle` | VDDH absent, VDDL cycles at 1 V/µs. IN toggles 0–1.32 V. |
| `probe` | Historical device characterization. Outside the gate-driver table. |

Switching and threshold benches share a solver trace for functional and
stress checks. All four switching benches use Gear, `reltol=1e-4` and
`tran 0.1n 3.01u 0 100p`. The last argument caps adaptive solver steps
at 100 ps as required by [§2](../spec/target-spec.md#2-verification-conditions).
The 0 nH benches use `chgtol=1e-18`. The inductive benches use
`chgtol=1e-14` and isolated voltage followers driving 1 nF copies of
`pg`, `ngf`, OUT, GND and VDDH. The capacitors make the step sensitive
to ringing on the die side of the leads. Each follower supplies a 1 mA
DC load on its replica to stabilize current convergence between edges.
These probes draw no current from the DUT. Timing uses the first
directed crossings after the third-cycle input midpoints, bounded by the
next input edge. ST integrates positive off-leg current from midpoint to
midpoint. The signed VSN and VSP ranges from 100 to 400 ns after each
midpoint check the quiet intervals independently of the full ST window.
Pin extrema cover the entire transient relative to die ground.
The point table includes pin minima/maxima, nominal-supply points, both
temperatures outside IQ/DRV grading and ungraded ringing currents.

Absent-rail runs use the 0 nH tolerances with a 1 ns step ceiling. The IN ramps
also have 100 ps breakpoints. After the transient, ngspice takes the
absolute value of each current sample before measuring peaks and means.
The table retains signed minima and maxima for the same 300 ns averaging
windows. These finite windows can include a settling tail.

Threshold ramps use Gear integration with `trtol=0.1`, `reltol=1e-4`,
`chgtol=1e-18` and a 2 µs ceiling. Each of 16 internal or output voltages
drives a 10 pF capacitor through a unity-gain voltage source. The sources
draw no input current. Capacitor charge error makes ngspice shorten its
steps around fast transitions while retaining the complete 1 V/ms ramp.
`t_event_step` records the largest interval across the two detector trips,
OUT release, completion, assertion and return below 0.20 V. A reported
complete ramp must resolve all six crossings within 1 ns per step.
[The solver comparison](ramp-convergence.md) repeats selected ramps with
both trapezoidal and Gear integration, tightening the ceiling and error
tolerance together.

With VDDL at zero nothing drives the level-shifter latch (`a`/`b`), so the VDDL benches
preset each state with `.ic`. Otherwise round-off picks it. `v_det_r` and
`v_det_f` are VDDL or VDDH when the detector output `uvok` crosses VDDH/2.
`v_ba_det` is V(b) − V(a) at the rising trip. Release is the first rising-ramp
sample above 0.20 V. Completion starts at the first subsequent sample
(including release) at or above half VDDH and must persist to the end of
the dwell. Assertion is the first falling-ramp sample below half VDDH.
UVL.8 covers samples before release and from assertion + 500 ns. The
slow-ramp `t_assert` is diagnostic. UVL.10 requires a separate fast step.
A duration of zero means both events occurred in one sample.

Each new record links `points.json` and, for a profiled transient,
`stress.csv` in its own frozen bundle. Stress is evaluated at all solver
samples from startup. Each row gives the signed extremum per observed
device/pair/bias class and its time. VBS/VBD use body minus source/drain.
SOA.1 uses the published temperatures and normal gate polarity. SOA.2
covers other temperatures and SOA.9 reverse polarity. SOA.4 requires
both |VGS| and |VBS| ≤ 10 mV. SOA.5 covers other drain bias. SOA.7 uses
0.30 V forward even when a larger reverse peak passes SOA.6. No isolated
devices are present. Model flags compare against PSP103 thresholds with
SWSOA=0, independently of the stress grade. Points retain emitted
warnings and failures. Truncated traces cannot pass.

To regenerate the benches, first follow [the netlisting instructions](../design/README.md).
After setting up the PDK below, run from the root of a Git checkout or
a `git archive`. Keep `--num-threads 1` for convergence baselines. The
portable deck hash includes this setting. The records used local ngspice 47
and one simulator thread per deck. The
switching and absent-rail reruns used NumPy 2.2.6, the ramps NumPy 2.6.0.
Rebuilding the reports from committed data needs only
Python. Install NumPy for simulations and the signed-bias test.

```bash
python3 -m pip install numpy
python3 sim/tools/build_benches.py --check
cd sim
for bench in sw_{full,lim}_{l0,l2} iq uvh_{hi,lo} uvl_{track,07} \
             uvl_{track,07}_on seq_vddl_absent_{toggle,hi} seq_vddh_absent_toggle
do
    python3 -m harness.cli run "$bench" --jobs 4 --num-threads 1 \
        --subset-reason "P45 uses +/-5% VDDH and paired VDDL. Generic +/-10% is outside SUP.2."
done
cd ..
python3 sim/tools/summarize.py
python3 sim/tools/summarize.py --check
```

For large runs, `fleet_points.py` scores on the simulation host. It works
from a Git checkout or a `git archive` exported by `repo-script-submit.py`.
Use a clean output directory for each solver plan. A batch job can run one
bench at a time. Collect all six convergence directories before importing.
These commands run the comparison and illustrate a single grid import.

```bash
python3 sim/tools/fleet_points.py convergence uvh_hi uvh_lo uvl_track uvl_07 uvl_track_on uvl_07_on --jobs 4
python3 sim/tools/ramp_convergence.py --collect sim/_fleet/convergence
python3 sim/tools/ramp_convergence.py --check
python3 sim/tools/fleet_points.py current sw_{full,lim}_{l0,l2} seq_vddl_absent_{toggle,hi} seq_vddh_absent_toggle --jobs 4
python3 sim/tools/current_convergence.py --collect sim/_fleet/current
python3 sim/tools/current_convergence.py --check
python3 sim/tools/fleet_points.py grid uvl_track --jobs 4
cd sim
python3 -m harness.cli run uvl_track --results _fleet/uvl_track \
    --subset-reason "P45 uses +/-5% VDDH and paired VDDL. Generic +/-10% is outside SUP.2."
```

Both local runs and `--results` imports write a `scoring` entry in each
point of `points.json`. It carries the source commit, simulator version and
hashes of the portable deck and scoring inputs. Both importers reject changed decks,
measurements, stress limits or trace scoring code. The convergence checks
reconstruct expected decks from the committed PDK metadata without
opening model files. Both require complete case lists without duplicates.
The ramp check requires every simulation to finish. The switching and
backfeed comparison reads each Gear baseline from the latest record
(100 ps for switching and 1 ns for absent rails). It records early stops
without using partial results and requires at least three completed runs
per point spanning both methods with matching functional grades. It also
compares the marginal `xul1n` VDS and `xopm` VGD stress peaks with the
same rows in the baseline stress table.
The unpreset VDDL diagnostics run once per input swing because
removing the preset makes the low and high benches electrically identical.

Runs with failed limits or incomplete points write records and exit 1.
For a correction use `--supersedes` with the prior record ID. The optional
`--backend batch` ships the grid as a `klt sim` deck-list request. Large
waveform transfers can time out. Raw files are local in either case.
The summary reads only committed tables and frozen inputs. Missing or
mismatched bundles stop regeneration before it writes either output.

## Pins

The harness pins IHP-Open-PDK **v0.3.0** and **ngspice >= 46** in
`toolchain.json`. PDK discovery reads `SOURCES`, `.fetched-version`, the
`version` field in a fleet install's `.pdk-store.json` or an exact Git tag.
`tools/build-osdi.sh` verifies the compiler download and builds OSDI models
from the PDK's Verilog-A with OpenVAF-Reloaded v24.0.1mob and libLLVM 21
on Linux.

## Reproduce

From the repo root (Linux needs `curl`, `dpkg-deb`, `git`):

```
git clone --depth 1 --branch v0.3.0 --filter=blob:none --sparse \
    https://github.com/IHP-GmbH/IHP-Open-PDK.git /tmp/IHP-Open-PDK
git -C /tmp/IHP-Open-PDK sparse-checkout set \
    ihp-sg13g2/libs.tech/ngspice ihp-sg13g2/libs.tech/verilog-a ihp-sg13g2/libs.tech/xschem
export PDK_ROOT=/tmp/IHP-Open-PDK PDK=ihp-sg13g2

sim/tools/build-osdi.sh            # build, then check the models load
sim/tools/build-osdi.sh --check    # check only

cd sim
python3 -m harness.cli run smoke --no-write
python3 -m harness.cli run smoke \
    --subset-reason "Harness bring-up smoke: one point (tt, 27 C, VDDH 3.0 V, VDDL 1.2 V) by design"
python3 -m harness.cli run sw_full_l0 --corners tt --subset-reason "..."   # one experiment, nine points, local
```

A wrong or unidentifiable PDK revision, an older ngspice, or a missing,
unloadable or wrong OSDI model stops the run before simulation with the reason.
`build-osdi.sh` also refuses to build from a PDK at an unpinned revision.

## Tests (no PDK or ngspice needed)

```
python3 -m unittest discover -s sim/tests -t sim
```
