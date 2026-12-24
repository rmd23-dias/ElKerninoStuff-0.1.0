# ElKerninoStuff-0.1.0

Read-only PS5 userland ELF diagnostics and firmware compatibility evidence tracking.

## Current scope

This repository contains:
- A minimal PS5SDK userland diagnostic payload source.
- CMake build configuration for the diagnostic ELF.
- A read-only ELF structural verifier with unit tests.
- A SHA-256 sidecar verifier with unit tests for downloaded/build artifacts.
- GitHub Actions QA for the read-only validators.
- Firmware 14.23 evidence audit and game compatibility matrix, keeping PS4 and PS5 package observations separate.

## Build the diagnostic

Use a compatible PS5Dev/PS5SDK checkout and follow [the diagnostic build guide](docs/ELF-DIAGNOSTIC.md).

Expected output: `bin/elkernino_elf_diag.elf`

## Verify ELF structure

```sh
python3 scripts/verify_elf.py bin/elkernino_elf_diag.elf
python3 -m unittest discover -s tests -v
```

The verifier checks basic ELF64 little-endian x86-64 structure, program-header
bounds, LOAD segments, static layout, and executable entry-point mapping. It
prints file size and SHA-256. It does not execute the payload or prove console
compatibility.

## Verify release artifact checksum

For a payload and checksum sidecar downloaded from the same release:

```sh
python3 scripts/verify_sha256.py kstuff.elf kstuff.elf.sha256
```

The checker accepts a SHA-256 digest with an optional filename and fails closed
on missing files, malformed sidecars, or mismatched digests. Always keep the
ELF and its sidecar from the same release source.

A checksum match proves the file matches that sidecar, not that the file is safe,
trustworthy, or compatible with a PS5 model/firmware. It does not inspect exploit
behavior, kernel patches, FPKG installation, licenses, or DRM.

## Firmware 14.23 status

See [docs/AUDIT-FW-14.23.md](docs/AUDIT-FW-14.23.md) and
[docs/FW-14.23-GAME-TEST-MATRIX.md](docs/FW-14.23-GAME-TEST-MATRIX.md).
ElKerninoStuff v0.1.2 is tracked as experimental; upstream demonstrations are
labeled as maintainer claims unless independently reproduced. No PS4 or PS5
FPKG + DLC compatibility claim is made for PS5 Fat CFI-1018 based solely on
those reports.

## Safety and scope

This project is limited to read-only diagnostics, build hygiene, documentation,
artifact integrity, and lawful homebrew validation. It does not implement
kernel exploit changes, package-signature bypasses, fake signing, license
circumvention, or DRM bypass.

A successful build, CI run, checksum check, or ELF structural check is not a
guarantee that a payload is safe or compatible with a particular console or
firmware.
