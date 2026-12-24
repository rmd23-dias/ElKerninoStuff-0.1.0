# ElKerninoStuff-0.1.0

Read-only PS5 userland ELF diagnostics and firmware compatibility evidence tracking.

## Current scope

This repository currently contains:
- A minimal PS5SDK userland diagnostic payload source.
- CMake build configuration for the diagnostic ELF.
- A read-only ELF structure verifier with unit tests.
- GitHub Actions QA for the verifier and repository checks.
- A firmware 14.23 evidence audit that keeps PS4 and PS5 package observations separate.

## Build the diagnostic

Use a compatible PS5Dev/PS5SDK checkout and follow [the diagnostic build guide](docs/ELF-DIAGNOSTIC.md).

Expected output:
`bin/elkernino_elf_diag.elf`

## Verify an ELF without executing it

```sh
python3 scripts/verify_elf.py bin/elkernino_elf_diag.elf
python3 -m unittest discover -s tests -v
```

The verifier checks basic ELF64 little-endian x86-64 structure, program-header
bounds, LOAD segments, static layout, and executable entry-point mapping. It
prints the file size and SHA-256. It does not run the payload or prove console
compatibility.

## Firmware 14.23 status

See [docs/AUDIT-FW-14.23.md](docs/AUDIT-FW-14.23.md). Upstream demonstrations
are labeled as maintainer claims unless independently reproduced. No PS4 or
PS5 FPKG compatibility claim is made for the target console based solely on
those reports.

## Safety and scope

This project is limited to read-only diagnostics, build hygiene, documentation,
artifact integrity, and lawful homebrew validation. It does not implement
kernel exploit changes, package-signature bypasses, fake signing, license
circumvention, or DRM bypass.

A successful build, CI run, or ELF structural check is not a guarantee that a
payload is safe or compatible with a particular console or firmware.
