# Read-only ELF verification

Run after building a payload:

```sh
python3 scripts/verify_elf.py bin/elkernino_elf_diag.elf
```

The checker validates the ELF magic, ELF64/little-endian encoding, x86-64 machine
type, program-header bounds, LOAD segment sizes, a non-interpreted (static)
layout, and that the entry point falls inside an executable LOAD segment. It
prints the exact byte size and SHA-256 so a test record can identify the artifact.

This is deliberately a structural check only. A PASS does **not** establish that
the payload runs on a particular PS5 model or firmware, and does not test kernel
offsets, exploit behavior, FPKG support, package signing, licenses, or DRM.
Never treat a successful structural check as permission to install or run an
unverified payload on a primary console.
