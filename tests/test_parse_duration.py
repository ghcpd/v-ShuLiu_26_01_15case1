"""Tests for the parse_duration function."""

import sys
import os
import unittest

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from duration_tools import parse_duration


class TestParseDurationBasic(unittest.TestCase):
    """Basic parsing tests for common duration formats."""

    def test_parse_seconds_short(self):
        """Test parsing short-form seconds."""
        self.assertEqual(parse_duration("30s"), 30)
        self.assertEqual(parse_duration("1s"), 1)
        self.assertEqual(parse_duration("0s"), 0)

    def test_parse_seconds_long(self):
        """Test parsing long-form seconds."""
        self.assertEqual(parse_duration("30 seconds"), 30)
        self.assertEqual(parse_duration("1 second"), 1)
        self.assertEqual(parse_duration("45sec"), 45)
        self.assertEqual(parse_duration("10 secs"), 10)

    def test_parse_minutes_short(self):
        """Test parsing short-form minutes."""
        self.assertEqual(parse_duration("1m"), 60)
        self.assertEqual(parse_duration("30m"), 1800)
        self.assertEqual(parse_duration("5m"), 300)

    def test_parse_minutes_long(self):
        """Test parsing long-form minutes."""
        self.assertEqual(parse_duration("1 minute"), 60)
        self.assertEqual(parse_duration("30 minutes"), 1800)
        self.assertEqual(parse_duration("5min"), 300)
        self.assertEqual(parse_duration("10 mins"), 600)

    def test_parse_hours_short(self):
        """Test parsing short-form hours."""
        self.assertEqual(parse_duration("1h"), 3600)
        self.assertEqual(parse_duration("2h"), 7200)

    def test_parse_hours_long(self):
        """Test parsing long-form hours."""
        self.assertEqual(parse_duration("1 hour"), 3600)
        self.assertEqual(parse_duration("2 hours"), 7200)
        self.assertEqual(parse_duration("1hr"), 3600)
        self.assertEqual(parse_duration("2 hrs"), 7200)

    def test_parse_days_short(self):
        """Test parsing short-form days."""
        self.assertEqual(parse_duration("1d"), 86400)
        self.assertEqual(parse_duration("2d"), 172800)

    def test_parse_days_long(self):
        """Test parsing long-form days."""
        self.assertEqual(parse_duration("1 day"), 86400)
        self.assertEqual(parse_duration("2 days"), 172800)


class TestParseDurationCompound(unittest.TestCase):
    """Tests for compound duration expressions."""

    def test_parse_hours_minutes(self):
        """Test parsing hours and minutes together."""
        self.assertEqual(parse_duration("1h 30m"), 5400)
        self.assertEqual(parse_duration("1h30m"), 5400)
        self.assertEqual(parse_duration("2h 15m"), 8100)

    def test_parse_hours_minutes_seconds(self):
        """Test parsing hours, minutes, and seconds."""
        self.assertEqual(parse_duration("1h 30m 45s"), 5445)
        self.assertEqual(parse_duration("1h30m45s"), 5445)

    def test_parse_days_hours_minutes(self):
        """Test parsing days, hours, and minutes."""
        self.assertEqual(parse_duration("1d 2h 30m"), 95400)

    def test_parse_full_compound(self):
        """Test parsing all units together."""
        self.assertEqual(parse_duration("1d 1h 1m 1s"), 90061)

    def test_parse_mixed_formats(self):
        """Test mixing short and long forms."""
        self.assertEqual(parse_duration("1 hour 30m"), 5400)
        self.assertEqual(parse_duration("1h 30 minutes"), 5400)


class TestParseDurationDecimals(unittest.TestCase):
    """Tests for decimal values."""

    def test_parse_decimal_hours(self):
        """Test parsing decimal hours."""
        self.assertEqual(parse_duration("1.5h"), 5400)
        self.assertEqual(parse_duration("2.5 hours"), 9000)

    def test_parse_decimal_minutes(self):
        """Test parsing decimal minutes."""
        self.assertEqual(parse_duration("1.5m"), 90)
        self.assertEqual(parse_duration("30.5 minutes"), 1830)

    def test_parse_decimal_seconds(self):
        """Test parsing decimal seconds (rounded)."""
        self.assertEqual(parse_duration("1.5s"), 2)  # rounds to 2
        self.assertEqual(parse_duration("1.4s"), 1)  # rounds to 1


class TestParseDurationCaseInsensitive(unittest.TestCase):
    """Tests for case insensitivity."""

    def test_uppercase_units(self):
        """Test uppercase unit letters."""
        self.assertEqual(parse_duration("1H"), 3600)
        self.assertEqual(parse_duration("30M"), 1800)
        self.assertEqual(parse_duration("45S"), 45)
        self.assertEqual(parse_duration("1D"), 86400)

    def test_mixed_case_units(self):
        """Test mixed case unit words."""
        self.assertEqual(parse_duration("1 Hour"), 3600)
        self.assertEqual(parse_duration("30 Minutes"), 1800)
        self.assertEqual(parse_duration("1 HOUR 30 MINUTES"), 5400)


class TestParseDurationDefaultUnit(unittest.TestCase):
    """Tests for bare numbers with default units."""

    def test_bare_number_default_seconds(self):
        """Test bare number with default seconds."""
        self.assertEqual(parse_duration("90"), 90)
        self.assertEqual(parse_duration("3600"), 3600)

    def test_bare_number_default_minutes(self):
        """Test bare number with minutes as default."""
        self.assertEqual(parse_duration("5", default_unit="minutes"), 300)
        self.assertEqual(parse_duration("90", default_unit="minutes"), 5400)

    def test_bare_number_default_hours(self):
        """Test bare number with hours as default."""
        self.assertEqual(parse_duration("1", default_unit="hours"), 3600)
        self.assertEqual(parse_duration("2", default_unit="hours"), 7200)

    def test_bare_decimal_with_default(self):
        """Test bare decimal with default unit."""
        self.assertEqual(parse_duration("1.5", default_unit="hours"), 5400)
        self.assertEqual(parse_duration("2.5", default_unit="minutes"), 150)


class TestParseDurationWhitespace(unittest.TestCase):
    """Tests for various whitespace handling."""

    def test_leading_trailing_whitespace(self):
        """Test whitespace is stripped."""
        self.assertEqual(parse_duration("  1h  "), 3600)
        self.assertEqual(parse_duration("\t30m\n"), 1800)

    def test_extra_internal_whitespace(self):
        """Test multiple spaces between components."""
        self.assertEqual(parse_duration("1h    30m"), 5400)
        self.assertEqual(parse_duration("1h  30m  15s"), 5415)

    def test_no_space_between_value_and_unit(self):
        """Test no space required between value and unit."""
        self.assertEqual(parse_duration("1h30m"), 5400)
        self.assertEqual(parse_duration("1hour30minutes"), 5400)


class TestParseDurationErrors(unittest.TestCase):
    """Tests for error handling."""

    def test_empty_string(self):
        """Test empty string raises ValueError."""
        with self.assertRaises(ValueError):
            parse_duration("")

    def test_whitespace_only(self):
        """Test whitespace-only string raises ValueError."""
        with self.assertRaises(ValueError):
            parse_duration("   ")

    def test_invalid_unit(self):
        """Test unrecognized unit raises ValueError."""
        with self.assertRaises(ValueError):
            parse_duration("5x")
        with self.assertRaises(ValueError):
            parse_duration("10 widgets")

    def test_non_string_input(self):
        """Test non-string input raises ValueError."""
        with self.assertRaises(ValueError):
            parse_duration(None)  # type: ignore
        with self.assertRaises(ValueError):
            parse_duration(123)  # type: ignore

    def test_garbage_input(self):
        """Test garbage input raises ValueError."""
        with self.assertRaises(ValueError):
            parse_duration("not a duration")


class TestParseDurationEdgeCases(unittest.TestCase):
    """Edge case tests."""

    def test_zero_values(self):
        """Test zero values."""
        self.assertEqual(parse_duration("0s"), 0)
        self.assertEqual(parse_duration("0h 0m 0s"), 0)
        self.assertEqual(parse_duration("0"), 0)

    def test_large_values(self):
        """Test large duration values."""
        self.assertEqual(parse_duration("365d"), 365 * 86400)
        self.assertEqual(parse_duration("1000h"), 1000 * 3600)

    def test_duplicate_units(self):
        """Test duplicate units are summed."""
        # Multiple occurrences of the same unit should be additive
        self.assertEqual(parse_duration("1h 1h"), 7200)
        self.assertEqual(parse_duration("30m 30m"), 3600)


if __name__ == "__main__":
    unittest.main()
