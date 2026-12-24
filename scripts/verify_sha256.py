#!/usr/bin/env python3
"""Verify an ELF payload against a SHA-256 sidecar; never executes the ELF."""
import hashlib
import re
import sys
from pathlib import Path

def fail(message):
    print(f"FAIL: {message}", file=sys.stderr)
    raise SystemExit(1)

def main():
    if len(sys.argv) != 3:
        fail("usage: verify_sha256.py <payload.elf> <payload.elf.sha256>")
    payload = Path(sys.argv[1])
    sidecar = Path(sys.argv[2])
    if not payload.is_file():
        fail(f"payload not found: {payload}")
    if not sidecar.is_file():
        fail(f"checksum sidecar not found: {sidecar}")
    text = sidecar.read_text(encoding="utf-8", errors="strict").strip()
    match = re.fullmatch(r"([0-9a-fA-F]{64})(?:\s+\*?[^\s]+)?", text)
    if not match:
        fail("sidecar must contain a SHA-256 hex digest, optionally followed by a filename")
    expected = match.group(1).lower()
    actual = hashlib.sha256(payload.read_bytes()).hexdigest()
    print(f"Expected SHA-256: {expected}")
    print(f"Actual SHA-256:   {actual}")
    if actual != expected:
        fail("SHA-256 mismatch; artifact does not match sidecar")
    print("PASS: payload matches SHA-256 sidecar")
    print("NOTE: checksum proves file integrity against this sidecar only; it does not prove safety or console compatibility.")

if __name__ == "__main__":
    main()
