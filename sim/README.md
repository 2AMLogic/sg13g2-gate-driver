# sim

Testbenches and PVT corner results (ngspice). `harness/` is the sim harness
(see [harness/README.md](harness/README.md)). `smoke/` is a single-point
harness bring-up bench, not the gate driver and not PVT coverage.

## Pins

IHP-Open-PDK **v0.3.0** and **ngspice >= 46** (`toolchain.json`); OSDI models
compiled from that PDK's Verilog-A by OpenVAF-Reloaded v24.0.1mob, whose
download (with libLLVM 21 on Linux) is sha256-checked by `tools/build-osdi.sh`.

## Reproduce

From the repo root (Linux needs `curl`, `dpkg-deb`, `git`):

```
git clone --depth 1 --branch v0.3.0 --filter=blob:none --sparse \
    https://github.com/IHP-GmbH/IHP-Open-PDK.git /tmp/IHP-Open-PDK
git -C /tmp/IHP-Open-PDK sparse-checkout set \
    ihp-sg13g2/libs.tech/ngspice ihp-sg13g2/libs.tech/verilog-a
export PDK_ROOT=/tmp/IHP-Open-PDK PDK=ihp-sg13g2

sim/tools/build-osdi.sh            # build, then check the models load
sim/tools/build-osdi.sh --check    # check only

cd sim
python3 -m harness.cli run smoke --no-write
python3 -m harness.cli run smoke \
    --subset-reason "Harness bring-up smoke: one point (tt, 27 C, VDDH 3.0 V, VDDL 1.2 V) by design"
```

A wrong or unidentifiable PDK revision, an older ngspice, or a missing,
unloadable or wrong OSDI model stops the run before simulation with the reason.
`build-osdi.sh` also refuses to build from a PDK at an unpinned revision.

## Tests (no PDK or ngspice needed)

```
python3 -m unittest discover -s sim/tests -t sim
```
