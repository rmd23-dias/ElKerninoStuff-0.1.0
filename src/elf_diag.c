/*
 * ElKerninoStuff - non-invasive ELF diagnostics
 *
 * This program performs userland-only checks. It does not access kernel
 * memory, patch the console, alter licenses, install packages, or bypass DRM.
 *
 * Build with a PS5 homebrew SDK/toolchain that provides a compatible
 * C runtime. A successful compile does not prove runtime compatibility.
 */
#include <stdio.h>
#include <stdint.h>
#include <stddef.h>
#include <stdlib.h>

static const char *architecture(void) {
#if defined(__x86_64__) || defined(_M_X64)
    return "x86_64";
#elif defined(__aarch64__)
    return "aarch64";
#elif defined(__i386__) || defined(_M_IX86)
    return "x86";
#else
    return "unknown";
#endif
}

static const char *endianness(void) {
    const uint16_t value = 1;
    return (*(const unsigned char *)&value == 1) ? "little-endian" : "big-endian";
}

int main(void) {
    puts("=== ElKerninoStuff: ELF Diagnostic ===");
    puts("Mode: userland-only / read-only");
    printf("Architecture: %s\n", architecture());
    printf("Pointer width: %u-bit\n", (unsigned)(sizeof(void *) * 8U));
    printf("Byte order: %s\n", endianness());
    printf("sizeof(int): %u\n", (unsigned)sizeof(int));
    printf("sizeof(long): %u\n", (unsigned)sizeof(long));
    printf("sizeof(size_t): %u\n", (unsigned)sizeof(size_t));
#if defined(__clang__)
    printf("Compiler: Clang %s\n", __clang_version__);
#elif defined(__GNUC__)
    printf("Compiler: GCC %s\n", __VERSION__);
#else
    puts("Compiler: unknown");
#endif
#ifdef __FreeBSD__
    puts("Compile target macro: FreeBSD");
#elif defined(__linux__)
    puts("Compile target macro: Linux");
#elif defined(__APPLE__)
    puts("Compile target macro: Apple");
#else
    puts("Compile target macro: not identified by common macros");
#endif
    puts("Result: diagnostic process reached main().");
    puts("Note: this does not identify firmware or validate FPKG support.");
    return EXIT_SUCCESS;
}
