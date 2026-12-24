# PS5 Firmware 14.23 Compatibility Audit

Date: 2026-12-24

## Target
- Console under evaluation: PS5 Fat Disc, model CFI-1018
- Firmware: 14.23
- Keep PS4 FPKG and PS5 FPKG observations separate.

## Latest upstream release reviewed

Repository: https://github.com/Fenix46/kstuff-ng-14.23
Release: v0.1.1 (published 2026-12-23)

The upstream release notes claim a fix for PS5 14.23 CRT startup and describe a
limited Minecraft launch test on retail 14.23. These remain maintainer claims;
this repository has not independently reproduced them on the target CFI-1018.

Release artifact metadata recorded during review:
- Asset: `kstuff.elf`
- Size: 2,071,064 bytes
- SHA-256: `53eafcda618a825c5e55a9c19a18eee2d8f9741a0256631288cf9d3cd579e1cd`
- A checksum sidecar is published with the release.
- Reviewed merge commit: `1df18a5d40820d8e71a052a3dfe38cf93487d39a`; GitHub reported it unsigned.

The upstream change description says an SDK CRT startup incompatibility was
addressed for 14.23. This may explain earlier pre-main startup failures, but it
does not establish stability or broad compatibility on this console.

## Compatibility status

| Test target | Evidence | Status |
|---|---|---|
| Diagnostic userland ELF | Built locally; ELF structure checked | Build-validated, not hardware-validated |
| Kstuff startup on 14.23 | Upstream v0.1.1 maintainer claim | Not independently verified |
| PS4 FPKG install/launch on PS5 14.23 | No repeatable end-to-end test recorded | Not verified |
| PS5 FPKG install/launch on PS5 14.23 | Limited upstream Minecraft claim only | Not generally verified |
| CFI-1018 repeatability/stability | No independent test record | Unknown |

A firmware-profile entry, exploit entry, accepted ELF, notification, or one
maintainer demonstration is not proof of general package installation and launch
compatibility.

## Artifact validation

The repository includes `scripts/verify_elf.py`, a read-only structural checker.
It verifies ELF64 little-endian x86-64 headers, program-header bounds, LOAD
segments, absence of an interpreter segment, and executable entry-point mapping.
It reports the exact size and SHA-256 for reproducible test records.

A structural PASS is not a hardware test and does not establish firmware,
kernel, exploit, package, account, or license compatibility.

## Evidence required before changing a compatibility status

Record each test separately:
1. Exact console model and firmware.
2. Loader and payload release identifiers.
3. Artifact source URL, byte size, and SHA-256.
4. Exact operation attempted and complete error/output.
5. Whether the operation succeeded, and whether the result survived a cold reboot.
6. Repeatability across controlled attempts.

Do not combine PS4 and PS5 package results into one pass/fail result. Do not
describe an upstream maintainer demonstration as an independent test.

## Safe work in this repository

- Build and structurally validate a non-invasive userland diagnostic ELF.
- Run source/documentation QA.
- Record artifact metadata and console observations.
- Inspect package metadata read-only (format, title ID, content ID, declared
  firmware requirement, and file integrity).
- Verify downloaded artifacts against hashes published by their maintainers.

## Scope boundary

This repository does not implement or modify kernel patches, exploit chains,
package-signature checks, account licenses, or DRM controls to enable unlicensed
FPKG installation or execution.
