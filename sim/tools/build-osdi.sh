#!/usr/bin/env bash
# Compile the OSDI (Verilog-A) models named in sim/pdk.json from the located
# PDK's own sources, then check that ngspice loads them. Both modes refuse a PDK
# that is not at the revision pinned in sim/toolchain.json.
#
#   sim/tools/build-osdi.sh          # fetch the pinned compiler and compile
#   sim/tools/build-osdi.sh --check  # only check: exit 1 if missing/unloadable
#
# The PDK is located as the harness locates it (SG13G2_PDK_PATH, PDK_ROOT/PDK,
# built-in search roots). Output is written into that install's
# libs.tech/ngspice/osdi/, so on a shared host point it at a private copy.
# Downloads go to $SG13G2_TOOLS_CACHE (default ~/.cache/sg13g2-tools).
#
# Compiler and libLLVM pins are those of 2AMLogic/sg13g2-charge-pump's
# sim/tools/build-osdi.sh. Nothing is run before its sha256 matches.
set -euo pipefail

SIM_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
die() { echo "build-osdi.sh: $*" >&2; exit 1; }
check() { (cd "${SIM_DIR}" && python3 -m harness.osdi); }

case "${1:-}" in
  "") ;;
  --check) check; exit ;;
  *) echo "usage: build-osdi.sh [--check]" >&2; exit 2 ;;
esac

OPENVAF_TAG="v24.0.1mob"
OPENVAF_URL="https://github.com/OpenVAF/OpenVAF-Reloaded/releases/download/${OPENVAF_TAG}"
# The Linux release needs a libLLVM.so.21 that Ubuntu LTS does not ship.
LLVM_DEB_URL="https://apt.llvm.org/noble/pool/main/l/llvm-toolchain-21/libllvm21_21.1.8~++20251221032922+2078da43e25a-1~exp1~20251221153059.70_amd64.deb"
LLVM_DEB_SHA256="f1f058fff19f9d711c32b9efe5cd473dd2f0e7d5338d082fa5a25858322048cd"

case "$(uname -s)/$(uname -m)" in
  Linux/x86_64)  platform=linux-x86_64;  sha=3297e32f68becf5e0d4709d7f731d7d26f87f88dc136041334677d3ab36279e3 ;;
  Darwin/arm64)  platform=macos-aarch64; sha=b59a6d7ffba0cdc2e3d3d27edb62d686cde72e7fbe9931f7bed6a4538c15e85e ;;
  Darwin/x86_64) platform=macos-x86_64;  sha=1635e728a81830326c06d4f81e96f2a8943e661b906d4046084c35ff7595f41e ;;
  *) die "no pinned compiler for $(uname -s)/$(uname -m)" ;;
esac

# Line 1: variant directory. Following lines: required .osdi files.
resolved="$(cd "${SIM_DIR}" && python3 -c '
from harness.pdk import find_pdk
pdk = find_pdk()
print(pdk.path, *pdk.osdi_files, sep="\n")
')" || die "could not locate the PDK"
{ read -r PDK_DIR; mapfile_lines=(); while IFS= read -r line; do mapfile_lines+=("${line}"); done; } <<< "${resolved}"
[[ ${#mapfile_lines[@]} -gt 0 ]] || die "sim/pdk.json names no 'osdi' files"
(cd "${SIM_DIR}" && python3 -m harness.osdi --pin-only) || die "nothing was built"

CACHE="${SG13G2_TOOLS_CACHE:-${HOME}/.cache/sg13g2-tools}"
mkdir -p "${CACHE}"
CACHE="$(cd "${CACHE}" && pwd)"
# Concurrent builds share only the verified downloads; each unpacks privately.
WORK="$(mktemp -d "${CACHE}/run.XXXXXX")"
trap 'rm -rf "${WORK}"' EXIT

sha256_of() {
  local got
  if command -v sha256sum >/dev/null; then got="$(sha256sum "$1")"; else got="$(shasum -a 256 "$1")"; fi
  echo "${got%% *}"
}

fetch() {  # url sha256 destination -- verified on every use, cached or not
  local got file="$3"
  if [[ ! -f "$3" ]]; then
    echo "build-osdi.sh: fetching $1"
    file="${WORK}/$(basename "$3").part"
    curl -fsSL -o "${file}" "$1"
  fi
  got="$(sha256_of "${file}")"
  [[ "${got}" == "$2" ]] || { rm -f "${file}"; die "sha256 mismatch for $1: expected $2, got ${got}"; }
  [[ "${file}" == "$3" ]] || mv -f "${file}" "$3"  # atomic: same filesystem
}

asset="openvaf-r-${OPENVAF_TAG}-${platform}"
fetch "${OPENVAF_URL}/${asset}.tar.gz" "${sha}" "${CACHE}/${asset}.tar.gz"
tar -xzf "${CACHE}/${asset}.tar.gz" -C "${WORK}"
OPENVAF="${WORK}/${asset}/bin/openvaf-r"
[[ -x "${OPENVAF}" ]] || die "${OPENVAF} missing after extraction"

llvm_path=""
if [[ "${platform}" == linux-x86_64 ]]; then
  command -v dpkg-deb >/dev/null || die "dpkg-deb is needed to unpack libLLVM 21"
  fetch "${LLVM_DEB_URL}" "${LLVM_DEB_SHA256}" "${CACHE}/libllvm21.deb"
  dpkg-deb -x "${CACHE}/libllvm21.deb" "${WORK}/libllvm21"
  llvm_path="${WORK}/libllvm21/usr/lib/x86_64-linux-gnu"
elif command -v codesign >/dev/null; then
  # The macOS bundle's dylib signatures are stale; re-seal the verified bytes.
  for dylib in "${WORK}/${asset}"/lib/*.dylib; do
    codesign -v "${dylib}" 2>/dev/null || codesign --force --sign - "${dylib}"
  done
fi

# Same sources and flags as the PDK's libs.tech/verilog-a/openvaf-compile-va.sh.
for out in "${mapfile_lines[@]}"; do
  model="$(basename "${out}" .osdi)"
  case "${model}" in
    psp103|psp103_nqs) subdir=psp103 ;;
    *) subdir="${model}" ;;
  esac
  src="${PDK_DIR}/libs.tech/verilog-a/${subdir}"
  [[ -f "${src}/${model}.va" ]] || die "missing Verilog-A source ${src}/${model}.va"
  mkdir -p "$(dirname "${out}")"
  echo "build-osdi.sh: compiling ${model}.va -> ${out}"
  (cd "${src}" && LD_LIBRARY_PATH="${llvm_path}${LD_LIBRARY_PATH:+:${LD_LIBRARY_PATH}}" \
    "${OPENVAF}" -D__NGSPICE__ -o "${out}" "${model}.va")
done

check
