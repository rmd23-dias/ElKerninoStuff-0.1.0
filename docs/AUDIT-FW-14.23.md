# PS5 Firmware 14.23 Compatibility Audit

Date: 2026-12-24

## Target
- Console under evaluation: PS5 Fat Disc, model CFI-1018
- Firmware: 14.23
- Keep PS4 FPKG and PS5 FPKG observations separate.

## Latest upstream release reviewed

Repository: https://github.com/Fenix46/kstuff-ng-14.23
Release: v0.1.1 (published 2026-12-23)

The upstream release notes claim a fix for PS5 14.23 CRT startup and describe a limited Minecraft launch test on retail 14.23. These are maintainer claims; this repository has not independently reproduced them on the target CFI-1018 console.

Release artifact metadata recorded during review:
- Asset: `kstuff.elf`
- Size: 2,071,064 bytes
- SHA-256: `53eafcda618a825c5e55a9c19a18eee2d8f9741a0256631288cf9d3cd579e1cd`
- Sidecar checksum file is published with the release.
- Latest reviewed merge commit: `1df18a5d40820d8e71a052a3dfe38cf93487d39a`; GitHub reported its signature status as unsigned.

The upstream change description says an SDK CRT startup incompatibility was addressed for 14.23. This is a useful lead for explaining earlier pre-main startup failures, but does not prove the resulting payload is stable on this console.

## Compatibility status

| Test target | Current evidence | Status |
|---|---|---|
| Diagnostic userland ELF | Built locally; static ELF structure checked | Build-validated, not hardware-validated |
| Kstuff startup on 14.23 | Upstream v0.1.1 maintainer claim | Not independently verified here |
| PS4 FPKG install/launch on PS5 14.23 | No repeatable end-to-end test recorded | Not verified |
| PS5 FPKG install/launch on PS5 14.23 | Limited upstream Minecraft claim only | Not generally verified |
| CFI-1018 repeatability/stability | No independent test record | Unknown |

A firmware-profile entry, successful exploit entry, accepted ELF, or notification alone is not proof of FPKG installation and launch compatibility.

## Required evidence before changing status

Record each test separately:
1. Exact console model and firmware.
2. Loader and payload release identifiers.
3. Artifact source URL, byte size, and SHA-256.
4. Exact operation attempted and complete error/output.
5. Whether the package installed, appeared in the UI, launched, and ran after a cold reboot.
6. Repeatability across more than one controlled attempt.

Do not combine PS4 and PS5 package results into one pass/fail result. Do not describe an upstream maintainer demonstration as an independent test.

## Safe work in this repository

- Build and structurally validate a non-invasive userland diagnostic ELF.
- Run source/documentation QA in CI.
- Record artifact metadata and console observations.
- Inspect package metadata read-only (format, title ID, content ID, declared firmware requirement, file integrity).
- Verify downloaded artifacts against hashes published by their maintainers.

## Scope boundary

This repository does not implement or modify kernel patches, exploit chains, package-signature checks, account licenses, or DRM controls to enable unlicensed FPKG installation or execution.
