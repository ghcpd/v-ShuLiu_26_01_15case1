import datetime
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from duration_tools.formatter import format_duration, format_timedelta, parse_duration


class ParseDurationTests(unittest.TestCase):
    def test_parses_common_units(self):
        self.assertEqual(parse_duration("90s"), 90)
        self.assertEqual(parse_duration("1h 30m"), 5400)
        self.assertEqual(parse_duration("1h30m"), 5400)
        self.assertEqual(parse_duration("2d 3h 4m 5s"), 183845)

    def test_supports_decimals_and_case_insensitivity(self):
        self.assertEqual(parse_duration("1.5h"), 5400)
        self.assertEqual(parse_duration("0.5m"), 30)
        self.assertEqual(parse_duration("2 HOURS"), 7200)

    def test_allows_commas_and_default_unit(self):
        self.assertEqual(parse_duration("1h, 15m"), 4500)
        self.assertEqual(parse_duration("45", default_unit="minutes"), 2700)
        self.assertEqual(parse_duration("2.5", default_unit="hours"), 9000)

    def test_round_trip_with_formatter(self):
        seconds = 3723
        formatted = format_duration(seconds, style="short")
        self.assertEqual(parse_duration(formatted), seconds)

    def test_rejects_invalid_input(self):
        with self.assertRaises(ValueError):
            parse_duration("")
        with self.assertRaises(ValueError):
            parse_duration("5x")
        with self.assertRaises(ValueError):
            parse_duration("1h and 2m")
        with self.assertRaises(ValueError):
            parse_duration("1h 2")
        with self.assertRaises(ValueError):
            parse_duration("5", default_unit="centuries")


class FormattingCompatibilityTests(unittest.TestCase):
    def test_zero_and_basic_formatting(self):
        self.assertEqual(format_duration(0), "0s")
        self.assertEqual(format_duration(0, style="long"), "0 seconds")
        self.assertEqual(format_duration(65, style="short"), "1m 5s")
        self.assertEqual(format_duration(65, style="long"), "1 minute 5 seconds")

    def test_format_timedelta(self):
        delta = datetime.timedelta(minutes=2, seconds=30)
        self.assertEqual(format_timedelta(delta), "2m 30s")


if __name__ == "__main__":  # pragma: no cover - convenience
    unittest.main()
