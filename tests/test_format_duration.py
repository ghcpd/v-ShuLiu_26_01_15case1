"""Tests for the format_duration and format_timedelta functions.

These tests ensure backward compatibility with the existing formatting API.
"""

import sys
import os
import datetime
import unittest

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from duration_tools import format_duration, format_timedelta


class TestFormatDurationShort(unittest.TestCase):
    """Tests for format_duration with short style (default)."""

    def test_format_zero(self):
        """Test formatting zero seconds."""
        self.assertEqual(format_duration(0), "0s")

    def test_format_seconds_only(self):
        """Test formatting values less than a minute."""
        self.assertEqual(format_duration(30), "30s")
        self.assertEqual(format_duration(59), "59s")

    def test_format_minutes_only(self):
        """Test formatting whole minutes."""
        self.assertEqual(format_duration(60), "1m")
        self.assertEqual(format_duration(120), "2m")
        self.assertEqual(format_duration(300), "5m")

    def test_format_minutes_and_seconds(self):
        """Test formatting minutes with seconds."""
        self.assertEqual(format_duration(90), "1m 30s")
        self.assertEqual(format_duration(65), "1m 5s")

    def test_format_hours_only(self):
        """Test formatting whole hours."""
        self.assertEqual(format_duration(3600), "1h")
        self.assertEqual(format_duration(7200), "2h")

    def test_format_hours_and_minutes(self):
        """Test formatting hours with minutes."""
        self.assertEqual(format_duration(3660), "1h 1m")
        self.assertEqual(format_duration(5400), "1h 30m")

    def test_format_hours_minutes_seconds(self):
        """Test formatting hours, minutes, and seconds."""
        self.assertEqual(format_duration(3661), "1h 1m 1s")
        self.assertEqual(format_duration(3723), "1h 2m 3s")

    def test_format_days(self):
        """Test formatting days."""
        self.assertEqual(format_duration(86400), "1d")
        self.assertEqual(format_duration(172800), "2d")

    def test_format_days_and_hours(self):
        """Test formatting days with hours."""
        self.assertEqual(format_duration(90000), "1d 1h")

    def test_format_complex(self):
        """Test formatting complex durations."""
        self.assertEqual(format_duration(90061), "1d 1h 1m 1s")

    def test_format_float_rounds(self):
        """Test that float values are rounded."""
        self.assertEqual(format_duration(30.4), "30s")
        self.assertEqual(format_duration(30.6), "31s")

    def test_format_negative_returns_zero(self):
        """Test that negative values return zero."""
        self.assertEqual(format_duration(-10), "0s")


class TestFormatDurationLong(unittest.TestCase):
    """Tests for format_duration with long style."""

    def test_format_zero_long(self):
        """Test formatting zero seconds in long style."""
        self.assertEqual(format_duration(0, style="long"), "0 seconds")

    def test_format_singular_units(self):
        """Test singular unit names."""
        self.assertEqual(format_duration(1, style="long"), "1 second")
        self.assertEqual(format_duration(60, style="long"), "1 minute")
        self.assertEqual(format_duration(3600, style="long"), "1 hour")
        self.assertEqual(format_duration(86400, style="long"), "1 day")

    def test_format_plural_units(self):
        """Test plural unit names."""
        self.assertEqual(format_duration(2, style="long"), "2 seconds")
        self.assertEqual(format_duration(120, style="long"), "2 minutes")
        self.assertEqual(format_duration(7200, style="long"), "2 hours")
        self.assertEqual(format_duration(172800, style="long"), "2 days")

    def test_format_compound_long(self):
        """Test compound durations in long style."""
        self.assertEqual(format_duration(3661, style="long"), "1 hour 1 minute 1 second")
        self.assertEqual(format_duration(7322, style="long"), "2 hours 2 minutes 2 seconds")


class TestFormatDurationInvalidStyle(unittest.TestCase):
    """Tests for invalid style parameter."""

    def test_invalid_style_raises(self):
        """Test that invalid style raises ValueError."""
        with self.assertRaises(ValueError):
            format_duration(100, style="invalid")
        with self.assertRaises(ValueError):
            format_duration(100, style="")


class TestFormatTimedelta(unittest.TestCase):
    """Tests for format_timedelta function."""

    def test_format_timedelta_basic(self):
        """Test formatting timedelta objects."""
        delta = datetime.timedelta(hours=1, minutes=30)
        self.assertEqual(format_timedelta(delta), "1h 30m")

    def test_format_timedelta_long(self):
        """Test formatting timedelta with long style."""
        delta = datetime.timedelta(hours=2, minutes=15, seconds=30)
        self.assertEqual(format_timedelta(delta, style="long"), "2 hours 15 minutes 30 seconds")

    def test_format_timedelta_days(self):
        """Test formatting timedelta with days."""
        delta = datetime.timedelta(days=1, hours=2)
        self.assertEqual(format_timedelta(delta), "1d 2h")

    def test_format_timedelta_zero(self):
        """Test formatting zero timedelta."""
        delta = datetime.timedelta()
        self.assertEqual(format_timedelta(delta), "0s")


if __name__ == "__main__":
    unittest.main()
