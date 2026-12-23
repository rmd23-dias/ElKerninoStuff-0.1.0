/*
 * ElKerninoStuff - PS5 userland ELF diagnostic
 *
 * Uses the PS5SDK payload entrypoint. This diagnostic is read-only and
 * deliberately does not call kernel helpers or modify console state.
 */
#include <ps5/payload_main.h>

#include <stdio.h>
#include <stdint.h>
#include <stddef.h>

static const char *architecture(void) {
#if defined(__x86_64__)
    return "x86_64";
#elif defined(__aarch64__)
    return "aarch64";
#elif defined(__i386__)
    return "x86";
#else
    return "unknown";
#endif
}

static const char *endianness(void) {
    const uint16_t value = 1;
    return (*(const unsigned char *)&value == 1) ? "little-endian" : "big-endian";
}

int payload_main(struct payload_args *args) {
    (void)args; /* No kernel arguments or helpers are used. */

    puts("=== ElKerninoStuff: PS5 ELF Diagnostic ===");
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
    puts("Result: payload_main() was reached.");
    puts("This diagnostic does not test firmware offsets or FPKG support.");
    return 0;
}
