import importlib.util
import tempfile
import unittest
from pathlib import Path
from contextlib import redirect_stderr, redirect_stdout
from io import StringIO

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "verify_sha256.py"
SPEC = importlib.util.spec_from_file_location("verify_sha256", SCRIPT)
checker = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(checker)

class VerifySha256Tests(unittest.TestCase):
    def run_checker(self, payload, sidecar):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            binary, sums = root / "test.elf", root / "test.elf.sha256"
            binary.write_bytes(payload)
            sums.write_text(sidecar, encoding="utf-8")
            old = checker.sys.argv
            checker.sys.argv = ["verify_sha256.py", str(binary), str(sums)]
            out, err = StringIO(), StringIO()
            try:
                with redirect_stdout(out), redirect_stderr(err):
                    try:
                        checker.main()
                        code = 0
                    except SystemExit as exc:
                        code = exc.code if isinstance(exc.code, int) else 1
            finally:
                checker.sys.argv = old
            return code, out.getvalue(), err.getvalue()

    def test_matching_digest_passes(self):
        import hashlib
        payload = b"sample ELF bytes"
        digest = hashlib.sha256(payload).hexdigest()
        code, out, _ = self.run_checker(payload, digest + "  test.elf")
        self.assertEqual(code, 0)
        self.assertIn("PASS: payload matches", out)

    def test_mismatch_fails(self):
        code, _, err = self.run_checker(b"payload", "0" * 64)
        self.assertEqual(code, 1)
        self.assertIn("mismatch", err)

    def test_invalid_sidecar_fails(self):
        code, _, err = self.run_checker(b"payload", "not a checksum")
        self.assertEqual(code, 1)
        self.assertIn("sidecar", err)

if __name__ == "__main__":
    unittest.main()
