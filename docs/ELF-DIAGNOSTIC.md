# ELF Diagnostic Build and Test Guide

## Purpose
Build a small userland diagnostic ELF to determine whether the selected PS5 homebrew SDK/toolchain can produce a program that starts and reaches `main()`.

The program is deliberately non-invasive. It does not query or modify kernel memory, patch firmware, install PKG/FPKG files, change licenses, or circumvent DRM.

## Source
- `src/elf_diag.c`

## Build requirements
Use a PS5-compatible homebrew SDK/toolchain and its documented linker/runtime settings. This repository currently does not include an SDK, compiler toolchain, linker script, or a verified PS5 build recipe. Do not substitute ordinary desktop GCC output and assume it is a PS5-loadable ELF.

Record:
- SDK/toolchain name and version
- compiler and linker command
- output ELF SHA-256
- console model and firmware
- ELF loader version
- complete loader output and whether the diagnostic reaches `main()`

## Test procedure
1. Build using the SDK's official sample/build configuration.
2. Inspect the resulting ELF with the SDK's ELF inspection utility.
3. Confirm the ELF architecture, ABI, program headers, and required shared libraries match the loader's documented requirements.
4. Transfer the ELF using the loader's documented file-transfer method.
5. Run once on the target console and save the complete output.
6. If it fails before the first diagnostic line, record the loader error and binary hash. Do not repeatedly launch a payload that causes instability.

## Interpretation
- Reaching the first line proves only that the process entered `main()`.
- A compile success does not prove console compatibility.
- This diagnostic does not establish PS4 FPKG or PS5 FPKG installation/launch support.
- A firmware profile entry is not an end-to-end compatibility test.

## Current validation status
Source added; not compiled or tested on a PS5 in this environment. A verified PS5 SDK/toolchain and its build instructions are still required.
