import io
import sys
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from duration_tools.cli import main


def run_cli(argv, stdin_text=""):
    stdout = io.StringIO()
    stderr = io.StringIO()
    stdin = io.StringIO(stdin_text)

    with redirect_stdout(stdout), redirect_stderr(stderr):
        original_stdin = sys.stdin
        try:
            sys.stdin = stdin
            exit_code = main(argv)
        finally:
            sys.stdin = original_stdin

    return exit_code, stdout.getvalue(), stderr.getvalue()


class CliParseTests(unittest.TestCase):
    def test_parse_with_argument(self):
        code, out, err = run_cli(["parse", "1h"])
        self.assertEqual(code, 0)
        self.assertEqual(out.strip(), "3600")
        self.assertEqual(err, "")

    def test_parse_with_stdin(self):
        code, out, err = run_cli(["parse", "-"], stdin_text="90m")
        self.assertEqual(code, 0)
        self.assertEqual(out.strip(), "5400")
        self.assertEqual(err, "")

    def test_parse_reports_errors(self):
        code, out, err = run_cli(["parse", "nope"])
        self.assertEqual(code, 1)
        self.assertEqual(out.strip(), "")
        self.assertTrue(err.strip())


class CliFormatTests(unittest.TestCase):
    def test_format_still_works(self):
        code, out, err = run_cli(["format", "60"])
        self.assertEqual(code, 0)
        self.assertEqual(out.strip(), "1m")
        self.assertEqual(err, "")


if __name__ == "__main__":  # pragma: no cover - convenience
    unittest.main()
