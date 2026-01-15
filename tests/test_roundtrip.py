"""Tests for round-trip behavior between format_duration and parse_duration."""

import sys
import os
import unittest

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from duration_tools import format_duration, parse_duration


class TestRoundTrip(unittest.TestCase):
    """Tests that format -> parse returns the original value."""

    def test_roundtrip_seconds(self):
        """Test round-trip for various second values."""
        test_values = [0, 1, 30, 59, 60, 61, 90, 120, 300, 3600, 3661, 7200,
                       86400, 90061, 172800, 604800]
        for seconds in test_values:
            with self.subTest(seconds=seconds):
                formatted = format_duration(seconds)
                parsed = parse_duration(formatted)
                self.assertEqual(parsed, seconds,
                                f"Round-trip failed for {seconds}: "
                                f"formatted='{formatted}', parsed={parsed}")

    def test_roundtrip_long_style(self):
        """Test round-trip with long style formatting."""
        test_values = [1, 60, 61, 3600, 3661, 86400, 90061]
        for seconds in test_values:
            with self.subTest(seconds=seconds):
                formatted = format_duration(seconds, style="long")
                parsed = parse_duration(formatted)
                self.assertEqual(parsed, seconds,
                                f"Round-trip (long) failed for {seconds}: "
                                f"formatted='{formatted}', parsed={parsed}")

    def test_roundtrip_edge_cases(self):
        """Test round-trip for edge cases."""
        # Zero
        self.assertEqual(parse_duration(format_duration(0)), 0)

        # Very large values
        large = 365 * 24 * 60 * 60  # 1 year in seconds
        self.assertEqual(parse_duration(format_duration(large)), large)


class TestParseFormatEquivalence(unittest.TestCase):
    """Tests that parse produces values that format can handle."""

    def test_parse_to_format(self):
        """Test that parsed values format correctly."""
        test_cases = [
            ("1h", "1h"),
            ("30m", "30m"),
            ("1h 30m", "1h 30m"),
            ("90s", "1m 30s"),  # 90s formats to 1m 30s
            ("2 hours", "2h"),
            ("1 day 2 hours", "1d 2h"),
        ]
        for input_str, expected_format in test_cases:
            with self.subTest(input_str=input_str):
                seconds = parse_duration(input_str)
                formatted = format_duration(seconds)
                self.assertEqual(formatted, expected_format,
                                f"parse('{input_str}') = {seconds}, "
                                f"format({seconds}) = '{formatted}', "
                                f"expected '{expected_format}'")


if __name__ == "__main__":
    unittest.main()
