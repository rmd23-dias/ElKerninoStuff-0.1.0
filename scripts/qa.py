#!/usr/bin/env python3
"""Read-only repository QA for the PS5 userland diagnostic project."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
source_path = ROOT / "src/elf_diag.c"
cmake_path = ROOT / "CMakeLists.txt"
doc_path = ROOT / "docs/ELF-DIAGNOSTIC.md"

errors = []
for path in (source_path, cmake_path, doc_path):
    if not path.is_file():
        errors.append(f"Missing required file: {path.relative_to(ROOT)}")

if not errors:
    source = source_path.read_text(encoding="utf-8")
    cmake = cmake_path.read_text(encoding="utf-8")
    doc = doc_path.read_text(encoding="utf-8")

    if not re.search(r"\bint\s+payload_main\s*\(\s*struct\s+payload_args\s*\*\s*args\s*\)", source):
        errors.append("Diagnostic entrypoint payload_main(struct payload_args *args) not found.")
    if "No kernel arguments or helpers are used" not in source:
        errors.append("Expected read-only/no-kernel-use source annotation is missing.")
    if "ps5sdk_crt" not in cmake:
        errors.append("CMake configuration does not link ps5sdk_crt.")
    if "bin/elkernino_elf_diag.elf" not in doc:
        errors.append("Build guide does not document the expected ELF output path.")
    forbidden_markers = ("sceKernelGet", "kexec", "mprotect_kernel", "write_kernel")
    for marker in forbidden_markers:
        if marker in source:
            errors.append(f"Unexpected kernel-oriented marker in diagnostic source: {marker}")

if errors:
    print("Repository QA: FAIL")
    for error in errors:
        print(f"- {error}")
    sys.exit(1)

print("Repository QA: PASS")
print("- Required diagnostic files exist")
print("- Expected PS5SDK payload entrypoint is present")
print("- CMake links the PS5SDK CRT")
print("- Documentation records the expected output path")
print("- No listed kernel-oriented markers found")
print("Note: this is static repository QA, not a hardware or firmware compatibility test.")
