# PS5 Firmware 14.23 Compatibility Audit

Date: 2026-12-24 (updated after ElKerninoStuff v0.1.2 release)
Target console: PS5 Fat Disc, model CFI-1018
Firmware: 14.23
User's acceptance goal: PS4 FPKG + PS5 FPKG + matching DLC, stable after restart.
Status: **EXPERIMENTAL / NOT YET ACCEPTED FOR THIS CONSOLE**

## Latest release reviewed

Repository: https://github.com/Fenix46/kstuff-ng-14.23
Release: [ElKerninoStuff v0.1.2](https://github.com/Fenix46/kstuff-ng-14.23/releases/tag/v0.1.2)
Published: 2026-12-24
Release asset: `kstuff.elf`
Size: 2,071,064 bytes
SHA-256: `9f8a3524dfc21cb72f7b2c1dd4b07d94872edc60beaf09e67b1947b183954e2f`
The release publishes a matching `kstuff.elf.sha256` sidecar. Verify any downloaded file against that release's sidecar before use.

## What changed in v0.1.2

Release notes say the update:
- Adds FPKG profiles for PS5 firmware 14.20 and 14.22, with related kernel/A53 layout and MSGBUF/fixed-layout entries.
- Uses the 14.23 MSGBUF handler placement and alias-L2 bootstrap for the 14.20/14.22 profiles; far-write is stated to remain limited to 14.10 and below.
- Adds klog tee diagnostics, copying payload log lines into `kstuff_p3.log` as well as kernel log.
- Updates the displayed version to 0.1.2.

The release notes say it was built by GitHub Actions using PS5 Payload SDK master and SQLite 3.46.1. These are release/build claims, not independent hardware QA.

## What is and is not verified

The current README claims FPKG installation and Minecraft PS5 title `PPSA17221` version `01.059.000` launch verified on retail 14.23 hardware. This is a narrow project-reported success. It does not establish PS4 FPKG support, broad PS5 title compatibility, DLC functionality, rest-mode stability, or repeatability on the user's CFI-1018.

The v0.1.2 changelog does not identify a specific fix for the 14.23 alias-L2 gate readback issue or the retail PS5 title launch issue described below. Do not assume these are fixed merely because the release version changed.

## Open community reports reviewed

Issues in the project repository remain reports from individual testers; they are not universal failure findings:
- [Issue #1: 14.23 FPKG install failure at alias-1423 gate readback on PS5 Slim](https://github.com/Fenix46/kstuff-ng-14.23/issues/1). The report describes repeated patch-install failure on a Slim and says a full power-off did not resolve that reporter's attempts. It references related reports where a full power-off later helped. Status and reproducibility on v0.1.2 / CFI-1018 are not established here.
- [Issue #5: retail PS5 native games fail to launch after FPKG patch on 0.1.1](https://github.com/Fenix46/kstuff-ng-14.23/issues/5). The reporter describes PS5 retail titles failing with CE-100096-6 / verifyImage EICV after patch installation, while a PS4 title reportedly launches. This is specific to the reported Slim + 0.1.1 test; no confirmed v0.1.2 retest or CFI-1018 result was found.
- Issues #2–#4 describe earlier 0.1.0 startup/SDK problems. v0.1.2 release notes state it is built with SDK master including 14.23 support; the old v0.1.0 startup failure should not be treated as proof that v0.1.2 has the same failure.

## Compatibility verdict for the user's target

| Test | Evidence | Verdict |
|---|---|---|
| v0.1.2 ELF integrity | Release asset has published SHA-256 | Checksum-verifiable; not console validation |
| Payload startup on CFI-1018 FW 14.23 | No independent test record | Unknown |
| FPKG patch readiness | README/maintainer claim on retail 14.23; open Slim failure report | Experimental; not assured |
| PS5 FPKG install + launch | Minecraft one-title claim | Narrow positive signal only |
| PS4 FPKG install + launch | No repeatable test on user's exact model/FW recorded | Unverified |
| Matching DLC install/detection/gameplay | No adequate title-specific evidence | Unverified |
| Cold restart / rest-mode reliability | No target-console test record | Unknown |

**Recommendation: do not call v0.1.2 “fully good” for the user's goal and do not treat it as a guarantee.** The release is worth tracking as an experimental project, but current evidence does not meet the requested PS4 + PS5 FPKG + DLC acceptance standard on PS5 Fat CFI-1018 FW 14.23. Keep the console unchanged until this risk is acceptable and target-specific evidence exists.

## Evidence needed to mark a title PASS

Record separately for each PS4/PS5 title:
1. Exact console model and firmware.
2. Payload release/tag and artifact SHA-256.
3. Title ID, region, game version, and DLC IDs/versions.
4. Install result and full error/output.
5. Launch to gameplay and a meaningful stable offline session.
6. DLC detected and usable, where applicable.
7. Survival after full restart and repeatability.

A report from Slim/Pro, another firmware, another game region/version, or a one-time boot does not automatically prove compatibility on CFI-1018.

## Safe scope

This repo's audit and QA can record artifacts, inspect metadata read-only, verify hashes, maintain compatibility tables, and build non-invasive userland diagnostics. It does not implement or modify kernel exploit chains, package-signature checks, account licenses, or DRM bypass mechanisms.

## Sources
- ElKerninoStuff v0.1.2 release: https://github.com/Fenix46/kstuff-ng-14.23/releases/tag/v0.1.2
- Current upstream README: https://github.com/Fenix46/kstuff-ng-14.23/blob/main/README.md
- Issue #1 (14.23 install failure report): https://github.com/Fenix46/kstuff-ng-14.23/issues/1
- Issue #5 (retail PS5 title launch failure report on 0.1.1): https://github.com/Fenix46/kstuff-ng-14.23/issues/5
- Tgames 14.23 overview (2026-12-23): https://www.tgames.fr/en/news/12748-ps5-14-23-et-fpkg-elkerninostuff-kstuff-officieux
- Community discussion: https://www.reddit.com/r/PS5_Jailbreak/comments/1ys26i7/unofficial_kstuff_for_ps5_1423/
