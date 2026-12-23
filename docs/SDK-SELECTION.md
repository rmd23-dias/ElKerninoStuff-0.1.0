# PS5 ELF Diagnostic: SDK Selection

## Selected build SDK

The initial candidate is **PS5Dev/PS5SDK**:
https://github.com/PS5Dev/PS5SDK

Its upstream README describes a work-in-progress SDK for ELF payloads loaded by the PS5 WebKit-based ELF loader and simple homebrew. It is not a full application SDK.

Documented build dependencies:
- CMake 3.20 or newer
- Ninja
- Clang and lld

Documented build configuration:
```sh
export PS5SDK=/path/to/PS5SDK
cmake -G Ninja \
  -DCMAKE_C_COMPILER=clang \
  -DCMAKE_CXX_COMPILER=clang++ \
  -DCMAKE_TOOLCHAIN_FILE="$PS5SDK/cmake/toolchain-ps5.cmake" .
ninja
```

The repository must first be adapted to the SDK's own project/CRT conventions. The existing desktop-style `main()` diagnostic is not yet a confirmed PS5 payload entrypoint. Do not rename or link it as a PS5 ELF until the SDK sample structure has been checked.

## Firmware scope warning

The upstream README currently lists firmware-specific kernel-offset support only for:
3.00, 3.20, 3.21, 4.02, 4.03, 4.50, and 4.51.

Firmware 14.23 is not in that list. This matters for examples that use kernel helpers or firmware offsets. A simple userland diagnostic that avoids those helpers may not need a firmware offset profile, but compiling it does not prove that the ELF loader on a 14.23 console can start it.

## Safe scope

This project is limited to a read-only userland diagnostic:
- report compiler/ABI information available to the process;
- print a startup marker;
- exit without kernel access, firmware patching, package installation, license changes, or DRM circumvention.

No kernel read/write helpers, exploit code, package installer, or FPKG/DRM bypass is part of this diagnostic.

## Release gate

Do not publish an ELF as install-ready until all of these are recorded:
1. SDK commit/release and tool versions;
2. successful build log;
3. ELF architecture, ABI, program headers, and dependencies inspection;
4. SHA-256 of the exact artifact;
5. successful launch test on the target console and loader, with captured output.

Target hardware for the intended test: PS5 Fat Disc CFI-1018, firmware 14.23.

## Current status

SDK candidate identified; source adaptation, reproducible build, ELF inspection, and on-console test remain pending. The upstream SDK is explicitly work-in-progress. No verified PS5 ELF is produced by this document.
