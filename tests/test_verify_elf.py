import importlib.util
import struct
import tempfile
import unittest
from pathlib import Path
from contextlib import redirect_stderr, redirect_stdout
from io import StringIO

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "verify_elf.py"
SPEC = importlib.util.spec_from_file_location("verify_elf", SCRIPT)
verify_elf = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(verify_elf)


def make_elf(machine=62, interp=False, entry_exec=True):
    ident = b"\x7fELF" + bytes([2, 1, 1]) + bytes(9)
    e_type, e_machine, e_version = 2, machine, 1
    e_entry, e_phoff, e_shoff, e_flags = 0x400100, 64, 0, 0
    e_ehsize, e_phentsize, e_phnum = 64, 56, 2 if interp else 1
    header = ident + struct.pack(
        "<HHIQQQIHHHHHH", e_type, e_machine, e_version, e_entry,
        e_phoff, e_shoff, e_flags, e_ehsize, e_phentsize, e_phnum, 0, 0, 0
    )
    flags = 5 if entry_exec else 4
    load = struct.pack("<IIQQQQQQ", 1, flags, 0, 0x400000, 0x400000,
                       0x200, 0x200, 0x1000)
    phdrs = load
    if interp:
        phdrs += struct.pack("<IIQQQQQQ", 3, 4, 0x180, 0x400180, 0x400180,
                             8, 8, 1)
    return (header + phdrs).ljust(0x200, b"\0")


class VerifyElfTests(unittest.TestCase):
    def run_checker(self, payload):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "fixture.elf"
            path.write_bytes(payload)
            old_argv = verify_elf.sys.argv
            verify_elf.sys.argv = ["verify_elf.py", str(path)]
            out, err = StringIO(), StringIO()
            try:
                with redirect_stdout(out), redirect_stderr(err):
                    try:
                        verify_elf.main()
                        code = 0
                    except SystemExit as exc:
                        code = exc.code if isinstance(exc.code, int) else 1
            finally:
                verify_elf.sys.argv = old_argv
            return code, out.getvalue(), err.getvalue()

    def test_valid_static_x86_64(self):
        code, out, _ = self.run_checker(make_elf())
        self.assertEqual(code, 0)
        self.assertIn("PASS: ELF64", out)
        self.assertIn("SHA-256:", out)

    def test_reject_wrong_machine(self):
        code, _, err = self.run_checker(make_elf(machine=183))
        self.assertEqual(code, 1)
        self.assertIn("expected x86-64", err)

    def test_reject_interpreter(self):
        code, _, err = self.run_checker(make_elf(interp=True))
        self.assertEqual(code, 1)
        self.assertIn("PT_INTERP", err)

    def test_reject_non_executable_entry(self):
        code, _, err = self.run_checker(make_elf(entry_exec=False))
        self.assertEqual(code, 1)
        self.assertIn("entry point", err)

    def test_reject_truncated_file(self):
        code, _, err = self.run_checker(b"\x7fELF")
        self.assertEqual(code, 1)
        self.assertIn("truncated", err)


if __name__ == "__main__":
    unittest.main()
