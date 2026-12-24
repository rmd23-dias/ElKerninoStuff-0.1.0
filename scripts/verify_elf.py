#!/usr/bin/env python3
"""Read-only structural checks for a PS5 x86-64 ELF payload.

This does not execute the file or validate exploit, kernel, signing, package,
license, or firmware compatibility.
"""
import hashlib
import struct
import sys
from pathlib import Path

PT_LOAD = 1
PT_INTERP = 3
PF_X = 1

def fail(message):
    print(f"FAIL: {message}", file=sys.stderr)
    raise SystemExit(1)

def main():
    if len(sys.argv) != 2:
        fail("usage: verify_elf.py <payload.elf>")
    path = Path(sys.argv[1])
    if not path.is_file():
        fail(f"file not found: {path}")
    data = path.read_bytes()
    if len(data) < 64 or data[:4] != b"\x7fELF":
        fail("missing or truncated ELF header")
    ident = data[:16]
    if ident[4] != 2:
        fail("expected ELF64")
    if ident[5] != 1:
        fail("expected little-endian ELF")
    if ident[6] != 1:
        fail("unsupported ELF identification version")

    # ELF64 header fields after e_ident.
    fields = struct.unpack_from("<HHIQQQIHHHHHH", data, 16)
    e_type, e_machine, e_version, e_entry, e_phoff, e_shoff, e_flags, e_ehsize, e_phentsize, e_phnum, *_ = fields
    if e_machine != 62:
        fail(f"expected x86-64 machine (62), got {e_machine}")
    if e_version != 1 or e_ehsize != 64:
        fail("unexpected ELF version or header size")
    if e_phentsize != 56 or e_phnum == 0:
        fail("invalid or missing program header table")
    if e_phoff + e_phentsize * e_phnum > len(data):
        fail("program header table extends beyond file")

    loads = []
    has_interp = False
    for i in range(e_phnum):
        p_type, p_flags, p_offset, p_vaddr, p_paddr, p_filesz, p_memsz, p_align = struct.unpack_from(
            "<IIQQQQQQ", data, e_phoff + i * e_phentsize
        )
        if p_offset + p_filesz > len(data):
            fail(f"program header {i} extends beyond file")
        if p_type == PT_INTERP:
            has_interp = True
        if p_type == PT_LOAD:
            if p_filesz > p_memsz:
                fail(f"LOAD segment {i}: file size exceeds memory size")
            loads.append((p_vaddr, p_vaddr + p_memsz, p_flags))

    if has_interp:
        fail("unexpected PT_INTERP; expected a static payload")
    if not loads:
        fail("no PT_LOAD segments")
    if not any(start <= e_entry < end and flags & PF_X for start, end, flags in loads):
        fail("entry point is not inside an executable LOAD segment")

    digest = hashlib.sha256(data).hexdigest()
    print("PASS: ELF64 little-endian x86-64 structure")
    print(f"File: {path}")
    print(f"Bytes: {len(data)}")
    print(f"Entry: 0x{e_entry:x}")
    print(f"LOAD segments: {len(loads)}")
    print("Interpreter: none")
    print(f"SHA-256: {digest}")
    print("NOTE: structural validation only; not hardware or firmware validation.")

if __name__ == "__main__":
    main()
