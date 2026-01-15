"""Tests for duration_tools.cli module."""

import sys
import unittest
from io import StringIO
from pathlib import Path

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from duration_tools.cli import main


class TestCLIFormat(unittest.TestCase):
    """Tests for the 'format' CLI subcommand - backward compatibility."""

    def test_format_basic(self):
        """Test basic formatting via CLI."""
        stdout = StringIO()
        old_stdout = sys.stdout
        try:
            sys.stdout = stdout
            result = main(["format", "3600"])
        finally:
            sys.stdout = old_stdout

        self.assertEqual(result, 0)
        self.assertEqual(stdout.getvalue().strip(), "1h")

    def test_format_with_long_style(self):
        """Test formatting with long style via CLI."""
        stdout = StringIO()
        old_stdout = sys.stdout
        try:
            sys.stdout = stdout
            result = main(["format", "3600", "--style", "long"])
        finally:
            sys.stdout = old_stdout

        self.assertEqual(result, 0)
        self.assertEqual(stdout.getvalue().strip(), "1 hour")

    def test_format_complex(self):
        """Test complex duration formatting via CLI."""
        stdout = StringIO()
        old_stdout = sys.stdout
        try:
            sys.stdout = stdout
            result = main(["format", "5400"])  # 1h 30m
        finally:
            sys.stdout = old_stdout

        self.assertEqual(result, 0)
        self.assertEqual(stdout.getvalue().strip(), "1h 30m")

    def test_format_float(self):
        """Test formatting with float input via CLI."""
        stdout = StringIO()
        old_stdout = sys.stdout
        try:
            sys.stdout = stdout
            result = main(["format", "3601.5"])
        finally:
            sys.stdout = old_stdout

        self.assertEqual(result, 0)
        # 3601.5 rounds to 3602 seconds = 1h 0m 2s, but format skips 0 values
        self.assertEqual(stdout.getvalue().strip(), "1h 2s")


class TestCLIParse(unittest.TestCase):
    """Tests for the 'parse' CLI subcommand - new feature."""

    def test_parse_basic(self):
        """Test basic parsing via CLI."""
        stdout = StringIO()
        old_stdout = sys.stdout
        try:
            sys.stdout = stdout
            result = main(["parse", "1h 30m"])
        finally:
            sys.stdout = old_stdout

        self.assertEqual(result, 0)
        self.assertEqual(stdout.getvalue().strip(), "5400")

    def test_parse_single_unit(self):
        """Test parsing single unit via CLI."""
        stdout = StringIO()
        old_stdout = sys.stdout
        try:
            sys.stdout = stdout
            result = main(["parse", "2h"])
        finally:
            sys.stdout = old_stdout

        self.assertEqual(result, 0)
        self.assertEqual(stdout.getvalue().strip(), "7200")

    def test_parse_with_default_unit_minutes(self):
        """Test parsing with default unit set to minutes via CLI."""
        stdout = StringIO()
        old_stdout = sys.stdout
        try:
            sys.stdout = stdout
            result = main(["parse", "90", "--default-unit", "minutes"])
        finally:
            sys.stdout = old_stdout

        self.assertEqual(result, 0)
        self.assertEqual(stdout.getvalue().strip(), "5400")

    def test_parse_with_default_unit_hours(self):
        """Test parsing with default unit set to hours via CLI."""
        stdout = StringIO()
        old_stdout = sys.stdout
        try:
            sys.stdout = stdout
            result = main(["parse", "2", "--default-unit", "hours"])
        finally:
            sys.stdout = old_stdout

        self.assertEqual(result, 0)
        self.assertEqual(stdout.getvalue().strip(), "7200")

    def test_parse_complex(self):
        """Test parsing complex duration via CLI."""
        stdout = StringIO()
        old_stdout = sys.stdout
        try:
            sys.stdout = stdout
            result = main(["parse", "1d 2h 3m 4s"])
        finally:
            sys.stdout = old_stdout

        self.assertEqual(result, 0)
        self.assertEqual(stdout.getvalue().strip(), "93784")

    def test_parse_long_form(self):
        """Test parsing long form duration via CLI."""
        stdout = StringIO()
        old_stdout = sys.stdout
        try:
            sys.stdout = stdout
            result = main(["parse", "1 hour 30 minutes"])
        finally:
            sys.stdout = old_stdout

        self.assertEqual(result, 0)
        self.assertEqual(stdout.getvalue().strip(), "5400")

    def test_parse_invalid_returns_nonzero(self):
        """Test that parsing invalid input returns non-zero exit code."""
        stderr = StringIO()
        old_stderr = sys.stderr
        try:
            sys.stderr = stderr
            result = main(["parse", "invalid"])
        finally:
            sys.stderr = old_stderr

        self.assertEqual(result, 1)
        self.assertIn("Error", stderr.getvalue())

    def test_parse_empty_returns_nonzero(self):
        """Test that parsing empty string returns non-zero exit code."""
        stderr = StringIO()
        old_stderr = sys.stderr
        try:
            sys.stderr = stderr
            result = main(["parse", ""])
        finally:
            sys.stderr = old_stderr

        self.assertEqual(result, 1)


class TestCLIRoundTrip(unittest.TestCase):
    """Tests for round-trip behavior between format and parse CLI subcommands."""

    def test_roundtrip_via_cli(self):
        """Test round-trip: format -> parse returns original seconds."""
        # First format
        stdout_format = StringIO()
        old_stdout = sys.stdout
        try:
            sys.stdout = stdout_format
            result = main(["format", "5400"])
        finally:
            sys.stdout = old_stdout

        self.assertEqual(result, 0)
        formatted = stdout_format.getvalue().strip()

        # Then parse
        stdout_parse = StringIO()
        try:
            sys.stdout = stdout_parse
            result = main(["parse", formatted])
        finally:
            sys.stdout = old_stdout

        self.assertEqual(result, 0)
        self.assertEqual(stdout_parse.getvalue().strip(), "5400")


if __name__ == "__main__":
    unittest.main()
