"""Tests for duration_tools.formatter module."""

import datetime
import sys
import unittest
from pathlib import Path

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from duration_tools.formatter import (
    format_duration,
    format_timedelta,
    parse_duration,
)


class TestFormatDuration(unittest.TestCase):
    """Tests for format_duration function - backward compatibility."""

    def test_format_zero_short(self):
        self.assertEqual(format_duration(0), "0s")

    def test_format_zero_long(self):
        self.assertEqual(format_duration(0, style="long"), "0 seconds")

    def test_format_seconds_short(self):
        self.assertEqual(format_duration(45), "45s")

    def test_format_seconds_long(self):
        self.assertEqual(format_duration(45, style="long"), "45 seconds")

    def test_format_one_second_long(self):
        self.assertEqual(format_duration(1, style="long"), "1 second")

    def test_format_minutes_short(self):
        self.assertEqual(format_duration(120), "2m")

    def test_format_minutes_long(self):
        self.assertEqual(format_duration(120, style="long"), "2 minutes")

    def test_format_one_minute_long(self):
        self.assertEqual(format_duration(60, style="long"), "1 minute")

    def test_format_hours_short(self):
        self.assertEqual(format_duration(7200), "2h")

    def test_format_hours_long(self):
        self.assertEqual(format_duration(7200, style="long"), "2 hours")

    def test_format_one_hour_long(self):
        self.assertEqual(format_duration(3600, style="long"), "1 hour")

    def test_format_days_short(self):
        self.assertEqual(format_duration(172800), "2d")

    def test_format_days_long(self):
        self.assertEqual(format_duration(172800, style="long"), "2 days")

    def test_format_one_day_long(self):
        self.assertEqual(format_duration(86400, style="long"), "1 day")

    def test_format_combined_short(self):
        # 1 hour 5 minutes = 3600 + 300 = 3900
        self.assertEqual(format_duration(3900), "1h 5m")

    def test_format_combined_long(self):
        self.assertEqual(format_duration(3900, style="long"), "1 hour 5 minutes")

    def test_format_complex_short(self):
        # 1 day 2 hours 3 minutes 4 seconds = 86400 + 7200 + 180 + 4 = 93784
        self.assertEqual(format_duration(93784), "1d 2h 3m 4s")

    def test_format_complex_long(self):
        self.assertEqual(
            format_duration(93784, style="long"),
            "1 day 2 hours 3 minutes 4 seconds",
        )

    def test_format_float_rounds(self):
        # 3.6 seconds rounds to 4
        self.assertEqual(format_duration(3.6), "4s")
        # 3.4 seconds rounds to 3
        self.assertEqual(format_duration(3.4), "3s")

    def test_format_negative_returns_zero(self):
        self.assertEqual(format_duration(-5), "0s")
        self.assertEqual(format_duration(-5, style="long"), "0 seconds")

    def test_format_invalid_style_raises(self):
        with self.assertRaises(ValueError):
            format_duration(100, style="invalid")


class TestFormatTimedelta(unittest.TestCase):
    """Tests for format_timedelta function - backward compatibility."""

    def test_format_timedelta_short(self):
        delta = datetime.timedelta(hours=1, minutes=30)
        self.assertEqual(format_timedelta(delta), "1h 30m")

    def test_format_timedelta_long(self):
        delta = datetime.timedelta(hours=2, minutes=15, seconds=30)
        self.assertEqual(
            format_timedelta(delta, style="long"), "2 hours 15 minutes 30 seconds"
        )

    def test_format_timedelta_zero(self):
        delta = datetime.timedelta(0)
        self.assertEqual(format_timedelta(delta), "0s")


class TestParseDuration(unittest.TestCase):
    """Tests for parse_duration function - new feature."""

    # Basic unit parsing
    def test_parse_seconds_short(self):
        self.assertEqual(parse_duration("30s"), 30)

    def test_parse_seconds_long(self):
        self.assertEqual(parse_duration("30 seconds"), 30)

    def test_parse_second_singular(self):
        self.assertEqual(parse_duration("1 second"), 1)

    def test_parse_minutes_short(self):
        self.assertEqual(parse_duration("5m"), 300)

    def test_parse_minutes_long(self):
        self.assertEqual(parse_duration("5 minutes"), 300)

    def test_parse_minute_singular(self):
        self.assertEqual(parse_duration("1 minute"), 60)

    def test_parse_hours_short(self):
        self.assertEqual(parse_duration("2h"), 7200)

    def test_parse_hours_long(self):
        self.assertEqual(parse_duration("2 hours"), 7200)

    def test_parse_hour_singular(self):
        self.assertEqual(parse_duration("1 hour"), 3600)

    def test_parse_days_short(self):
        self.assertEqual(parse_duration("1d"), 86400)

    def test_parse_days_long(self):
        self.assertEqual(parse_duration("2 days"), 172800)

    def test_parse_day_singular(self):
        self.assertEqual(parse_duration("1 day"), 86400)

    # Combined units
    def test_parse_combined_hm(self):
        self.assertEqual(parse_duration("1h 30m"), 5400)

    def test_parse_combined_hms(self):
        self.assertEqual(parse_duration("1h 30m 45s"), 5445)

    def test_parse_combined_dhms(self):
        self.assertEqual(parse_duration("1d 2h 3m 4s"), 93784)

    def test_parse_combined_long(self):
        self.assertEqual(parse_duration("1 hour 30 minutes"), 5400)

    def test_parse_combined_mixed(self):
        self.assertEqual(parse_duration("1h 30 minutes"), 5400)

    # Case insensitivity
    def test_parse_case_insensitive_upper(self):
        self.assertEqual(parse_duration("1H 30M"), 5400)

    def test_parse_case_insensitive_mixed(self):
        self.assertEqual(parse_duration("1H 30m 45S"), 5445)

    def test_parse_case_insensitive_long(self):
        self.assertEqual(parse_duration("1 HOUR 30 MINUTES"), 5400)

    # Decimal values
    def test_parse_decimal_hours(self):
        self.assertEqual(parse_duration("1.5h"), 5400)

    def test_parse_decimal_minutes(self):
        self.assertEqual(parse_duration("1.5m"), 90)

    def test_parse_decimal_long(self):
        self.assertEqual(parse_duration("2.5 hours"), 9000)

    def test_parse_decimal_rounding(self):
        # 1.7 seconds should round to 2
        self.assertEqual(parse_duration("1.7s"), 2)
        # 1.3 seconds should round to 1
        self.assertEqual(parse_duration("1.3s"), 1)

    # Bare numbers with default_unit
    def test_parse_bare_number_default_seconds(self):
        self.assertEqual(parse_duration("90"), 90)

    def test_parse_bare_number_default_minutes(self):
        self.assertEqual(parse_duration("90", default_unit="minutes"), 5400)

    def test_parse_bare_number_default_hours(self):
        self.assertEqual(parse_duration("2", default_unit="hours"), 7200)

    def test_parse_bare_decimal_default_minutes(self):
        self.assertEqual(parse_duration("1.5", default_unit="minutes"), 90)

    # Whitespace handling
    def test_parse_leading_whitespace(self):
        self.assertEqual(parse_duration("  1h 30m"), 5400)

    def test_parse_trailing_whitespace(self):
        self.assertEqual(parse_duration("1h 30m  "), 5400)

    def test_parse_extra_whitespace(self):
        self.assertEqual(parse_duration("1h   30m"), 5400)

    def test_parse_no_space_between_units(self):
        # "1h30m" - no space between, should still work
        self.assertEqual(parse_duration("1h30m"), 5400)

    # Alternative unit names
    def test_parse_sec(self):
        self.assertEqual(parse_duration("30sec"), 30)

    def test_parse_secs(self):
        self.assertEqual(parse_duration("30secs"), 30)

    def test_parse_min(self):
        self.assertEqual(parse_duration("5min"), 300)

    def test_parse_mins(self):
        self.assertEqual(parse_duration("5mins"), 300)

    def test_parse_hr(self):
        self.assertEqual(parse_duration("2hr"), 7200)

    def test_parse_hrs(self):
        self.assertEqual(parse_duration("2hrs"), 7200)

    # Edge cases
    def test_parse_zero(self):
        self.assertEqual(parse_duration("0s"), 0)

    def test_parse_zero_bare(self):
        self.assertEqual(parse_duration("0"), 0)

    def test_parse_large_value(self):
        # 365 days
        self.assertEqual(parse_duration("365d"), 31536000)

    # Error cases
    def test_parse_empty_string_raises(self):
        with self.assertRaises(ValueError):
            parse_duration("")

    def test_parse_whitespace_only_raises(self):
        with self.assertRaises(ValueError):
            parse_duration("   ")

    def test_parse_invalid_unit_raises(self):
        with self.assertRaises(ValueError):
            parse_duration("5x")

    def test_parse_invalid_format_raises(self):
        with self.assertRaises(ValueError):
            parse_duration("abc")

    def test_parse_negative_raises(self):
        with self.assertRaises(ValueError):
            parse_duration("-5s")

    def test_parse_invalid_default_unit_raises(self):
        with self.assertRaises(ValueError):
            parse_duration("5", default_unit="weeks")


class TestRoundTrip(unittest.TestCase):
    """Tests for round-trip behavior between format and parse."""

    def test_roundtrip_simple(self):
        original = 3600
        formatted = format_duration(original)
        parsed = parse_duration(formatted)
        self.assertEqual(parsed, original)

    def test_roundtrip_complex(self):
        original = 93784  # 1d 2h 3m 4s
        formatted = format_duration(original)
        parsed = parse_duration(formatted)
        self.assertEqual(parsed, original)

    def test_roundtrip_long_style(self):
        original = 5400  # 1 hour 30 minutes
        formatted = format_duration(original, style="long")
        parsed = parse_duration(formatted)
        self.assertEqual(parsed, original)

    def test_roundtrip_timedelta(self):
        delta = datetime.timedelta(hours=2, minutes=30, seconds=15)
        formatted = format_timedelta(delta)
        parsed = parse_duration(formatted)
        self.assertEqual(parsed, int(delta.total_seconds()))


if __name__ == "__main__":
    unittest.main()
