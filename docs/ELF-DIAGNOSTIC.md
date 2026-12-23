# PS5 ELF Diagnostic Build and Test Guide

## Purpose
Build a minimal PS5 userland diagnostic ELF using the PS5SDK payload entrypoint. It reports basic compiler/ABI information and confirms whether execution reached `payload_main()`.

The program is deliberately non-invasive. It does not query or modify kernel memory, patch firmware, install PKG/FPKG files, change licenses, or circumvent DRM.

## Source and build files
- `src/elf_diag.c`
- `CMakeLists.txt`

## SDK requirements
Use the official [PS5Dev/PS5SDK](https://github.com/PS5Dev/PS5SDK) checkout. Its README documents CMake 3.20+, Ninja, Clang/lld, the `cmake/toolchain-ps5.cmake` toolchain file, and the `ps5sdk_crt` runtime library. The SDK is work-in-progress and is intended for ELF payloads/simple homebrew, not full native applications.

The SDK's documented entrypoint is `payload_main(struct payload_args *args)`; the diagnostic now uses this entrypoint and does not use the kernel helper APIs.

## Build outline
1. Obtain and build/install the PS5SDK according to its own README. If using a source checkout rather than a release, build the SDK library first.
2. Set `PS5SDK` to the SDK checkout root.
3. Configure this project with Clang and the SDK toolchain:
   ```sh
   export PS5SDK=/path/to/PS5SDK
   cmake -S . -B build -G Ninja \
     -DCMAKE_C_COMPILER=clang \
     -DCMAKE_CXX_COMPILER=clang++ \
     -DCMAKE_TOOLCHAIN_FILE="$PS5SDK/cmake/toolchain-ps5.cmake"
   cmake --build build
   ```
4. Expected output path, if the build succeeds: `bin/elkernino_elf_diag.elf`.

## Important firmware limitation
The upstream SDK README lists firmware-specific kernel-offset support only for 3.00, 3.20, 3.21, 4.02, 4.03, 4.50, and 4.51. Firmware 14.23 is not listed. This diagnostic does not call kernel helpers, so it does not need those offsets; however, that does not prove the loader or runtime is compatible with the user's 14.23 console.

## Validation gate
A successful compile is not proof of a working PS5 payload. Before calling the ELF install-ready, record:
- SDK commit/release and tool versions;
- complete configure/build log;
- ELF architecture, ABI, program headers, and dependencies;
- SHA-256 of the exact artifact;
- successful launch output from the target PS5 Fat Disc CFI-1018 on firmware 14.23 using the actual loader.

If the payload fails before printing its first line, preserve the loader error and binary hash. Do not repeatedly launch a failing payload.

## Scope
This diagnostic does not install games, establish PS4/PS5 FPKG compatibility, change account licenses, or bypass DRM.
