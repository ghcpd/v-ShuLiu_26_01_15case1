"""Tests for the CLI module."""

import sys
import os
import unittest
from io import StringIO

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from duration_tools.cli import main


class TestCLIFormat(unittest.TestCase):
    """Tests for the format CLI subcommand."""

    def test_format_basic(self):
        """Test basic format command."""
        old_stdout = sys.stdout
        sys.stdout = StringIO()
        try:
            exit_code = main(["format", "3600"])
            output = sys.stdout.getvalue().strip()
        finally:
            sys.stdout = old_stdout

        self.assertEqual(exit_code, 0)
        self.assertEqual(output, "1h")

    def test_format_long_style(self):
        """Test format command with long style."""
        old_stdout = sys.stdout
        sys.stdout = StringIO()
        try:
            exit_code = main(["format", "3661", "--style", "long"])
            output = sys.stdout.getvalue().strip()
        finally:
            sys.stdout = old_stdout

        self.assertEqual(exit_code, 0)
        self.assertEqual(output, "1 hour 1 minute 1 second")

    def test_format_zero(self):
        """Test formatting zero."""
        old_stdout = sys.stdout
        sys.stdout = StringIO()
        try:
            exit_code = main(["format", "0"])
            output = sys.stdout.getvalue().strip()
        finally:
            sys.stdout = old_stdout

        self.assertEqual(exit_code, 0)
        self.assertEqual(output, "0s")


class TestCLIParse(unittest.TestCase):
    """Tests for the parse CLI subcommand."""

    def test_parse_basic(self):
        """Test basic parse command."""
        old_stdout = sys.stdout
        sys.stdout = StringIO()
        try:
            exit_code = main(["parse", "1h 30m"])
            output = sys.stdout.getvalue().strip()
        finally:
            sys.stdout = old_stdout

        self.assertEqual(exit_code, 0)
        self.assertEqual(output, "5400")

    def test_parse_hours(self):
        """Test parsing hours."""
        old_stdout = sys.stdout
        sys.stdout = StringIO()
        try:
            exit_code = main(["parse", "2h"])
            output = sys.stdout.getvalue().strip()
        finally:
            sys.stdout = old_stdout

        self.assertEqual(exit_code, 0)
        self.assertEqual(output, "7200")

    def test_parse_with_default_unit(self):
        """Test parsing with custom default unit."""
        old_stdout = sys.stdout
        sys.stdout = StringIO()
        try:
            exit_code = main(["parse", "5", "--default-unit", "minutes"])
            output = sys.stdout.getvalue().strip()
        finally:
            sys.stdout = old_stdout

        self.assertEqual(exit_code, 0)
        self.assertEqual(output, "300")

    def test_parse_invalid_input(self):
        """Test parsing invalid input returns error."""
        old_stdout = sys.stdout
        old_stderr = sys.stderr
        sys.stdout = StringIO()
        sys.stderr = StringIO()
        try:
            exit_code = main(["parse", "not a duration"])
        finally:
            sys.stdout = old_stdout
            sys.stderr = old_stderr

        self.assertEqual(exit_code, 1)

    def test_parse_complex(self):
        """Test parsing complex duration."""
        old_stdout = sys.stdout
        sys.stdout = StringIO()
        try:
            exit_code = main(["parse", "1d 2h 30m 15s"])
            output = sys.stdout.getvalue().strip()
        finally:
            sys.stdout = old_stdout

        self.assertEqual(exit_code, 0)
        # 1 day = 86400, 2 hours = 7200, 30 min = 1800, 15 sec = 15
        # Total = 95415
        self.assertEqual(output, "95415")


class TestCLIRoundTrip(unittest.TestCase):
    """Tests for round-trip behavior between format and parse."""

    def test_roundtrip_simple(self):
        """Test that format -> parse gives original value."""
        # Format 5400 seconds, then parse the result
        old_stdout = sys.stdout
        sys.stdout = StringIO()
        try:
            main(["format", "5400"])
            formatted = sys.stdout.getvalue().strip()
        finally:
            sys.stdout = old_stdout

        # Now parse it back
        old_stdout = sys.stdout
        sys.stdout = StringIO()
        try:
            main(["parse", formatted])
            parsed = sys.stdout.getvalue().strip()
        finally:
            sys.stdout = old_stdout

        self.assertEqual(parsed, "5400")

    def test_roundtrip_complex(self):
        """Test round-trip with complex duration."""
        original = "90061"  # 1d 1h 1m 1s

        old_stdout = sys.stdout
        sys.stdout = StringIO()
        try:
            main(["format", original])
            formatted = sys.stdout.getvalue().strip()
        finally:
            sys.stdout = old_stdout

        old_stdout = sys.stdout
        sys.stdout = StringIO()
        try:
            main(["parse", formatted])
            parsed = sys.stdout.getvalue().strip()
        finally:
            sys.stdout = old_stdout

        self.assertEqual(parsed, original)


if __name__ == "__main__":
    unittest.main()
