"""Tests for duration_tools.formatter module."""

import datetime
import unittest
from duration_tools.formatter import format_duration, format_timedelta, parse_duration


class TestFormatDuration(unittest.TestCase):
    """Test existing formatting functionality to ensure backward compatibility."""
    
    def test_format_duration_short_style(self):
        """Test short style formatting (default)."""
        self.assertEqual(format_duration(0), "0s")
        self.assertEqual(format_duration(1), "1s")
        self.assertEqual(format_duration(60), "1m")
        self.assertEqual(format_duration(61), "1m 1s")
        self.assertEqual(format_duration(3661), "1h 1m 1s")
        self.assertEqual(format_duration(90061), "1d 1h 1m 1s")
    
    def test_format_duration_long_style(self):
        """Test long style formatting."""
        self.assertEqual(format_duration(0, style="long"), "0 seconds")
        self.assertEqual(format_duration(1, style="long"), "1 second")
        self.assertEqual(format_duration(60, style="long"), "1 minute")
        self.assertEqual(format_duration(61, style="long"), "1 minute 1 second")
        self.assertEqual(format_duration(3661, style="long"), "1 hour 1 minute 1 second")
        self.assertEqual(format_duration(90061, style="long"), "1 day 1 hour 1 minute 1 second")
    
    def test_format_duration_plurals(self):
        """Test plural forms in long style."""
        self.assertEqual(format_duration(2, style="long"), "2 seconds")
        self.assertEqual(format_duration(120, style="long"), "2 minutes")
        self.assertEqual(format_duration(7200, style="long"), "2 hours")
        self.assertEqual(format_duration(172800, style="long"), "2 days")
    
    def test_format_duration_with_float(self):
        """Test formatting with float input (should round)."""
        self.assertEqual(format_duration(61.4), "1m 1s")  # rounds down
        self.assertEqual(format_duration(61.6), "1m 2s")  # rounds up
    
    def test_format_duration_negative_zero(self):
        """Test negative and zero values."""
        self.assertEqual(format_duration(-1), "0s")
        self.assertEqual(format_duration(0), "0s")
        self.assertEqual(format_duration(-1, style="long"), "0 seconds")
    
    def test_format_duration_invalid_style(self):
        """Test invalid style parameter."""
        with self.assertRaises(ValueError):
            format_duration(60, style="invalid")


class TestFormatTimedelta(unittest.TestCase):
    """Test timedelta formatting."""
    
    def test_format_timedelta_basic(self):
        """Test basic timedelta formatting."""
        delta = datetime.timedelta(hours=1, minutes=30)
        self.assertEqual(format_timedelta(delta), "1h 30m")
        self.assertEqual(format_timedelta(delta, style="long"), "1 hour 30 minutes")


class TestParseDuration(unittest.TestCase):
    """Test duration parsing functionality."""
    
    def test_parse_duration_basic_units(self):
        """Test parsing basic unit abbreviations."""
        self.assertEqual(parse_duration("1s"), 1)
        self.assertEqual(parse_duration("1m"), 60)
        self.assertEqual(parse_duration("1h"), 3600)
        self.assertEqual(parse_duration("1d"), 86400)
    
    def test_parse_duration_long_units(self):
        """Test parsing long form units."""
        self.assertEqual(parse_duration("1 second"), 1)
        self.assertEqual(parse_duration("1 minute"), 60)
        self.assertEqual(parse_duration("1 hour"), 3600)
        self.assertEqual(parse_duration("1 day"), 86400)
        
        # Test plurals
        self.assertEqual(parse_duration("2 seconds"), 2)
        self.assertEqual(parse_duration("2 minutes"), 120)
        self.assertEqual(parse_duration("2 hours"), 7200)
        self.assertEqual(parse_duration("2 days"), 172800)
    
    def test_parse_duration_mixed_units(self):
        """Test parsing expressions with multiple units."""
        self.assertEqual(parse_duration("1h 30m"), 5400)  # 3600 + 1800
        self.assertEqual(parse_duration("1d 2h 3m 4s"), 93784)  # 86400 + 7200 + 180 + 4
        self.assertEqual(parse_duration("2h 15m"), 8100)  # 7200 + 900
    
    def test_parse_duration_decimals(self):
        """Test parsing decimal values."""
        self.assertEqual(parse_duration("1.5h"), 5400)  # 1.5 * 3600
        self.assertEqual(parse_duration("2.5 minutes"), 150)  # 2.5 * 60
        self.assertEqual(parse_duration("0.5s"), 0)  # rounds to 0
    
    def test_parse_duration_case_insensitive(self):
        """Test case insensitive parsing."""
        self.assertEqual(parse_duration("1H"), 3600)
        self.assertEqual(parse_duration("30M"), 1800)
        self.assertEqual(parse_duration("1 HOUR"), 3600)
        self.assertEqual(parse_duration("5 MINUTES"), 300)
    
    def test_parse_duration_whitespace_handling(self):
        """Test various whitespace scenarios."""
        self.assertEqual(parse_duration("  1h  30m  "), 5400)
        self.assertEqual(parse_duration("1h30m"), 5400)
        self.assertEqual(parse_duration("1 h 30 m"), 5400)
    
    def test_parse_duration_bare_numbers(self):
        """Test bare numbers with default units."""
        self.assertEqual(parse_duration("60"), 60)  # default is seconds
        self.assertEqual(parse_duration("60", default_unit="minutes"), 3600)
        self.assertEqual(parse_duration("1", default_unit="hours"), 3600)
        self.assertEqual(parse_duration("1.5", default_unit="hours"), 5400)
    
    def test_parse_duration_alternative_abbreviations(self):
        """Test alternative abbreviations."""
        self.assertEqual(parse_duration("1hr"), 3600)
        self.assertEqual(parse_duration("2hrs"), 7200)
        self.assertEqual(parse_duration("5min"), 300)
        self.assertEqual(parse_duration("10mins"), 600)
        self.assertEqual(parse_duration("30sec"), 30)
        self.assertEqual(parse_duration("45secs"), 45)
    
    def test_parse_duration_error_cases(self):
        """Test various error conditions."""
        # Empty or whitespace
        with self.assertRaises(ValueError):
            parse_duration("")
        with self.assertRaises(ValueError):
            parse_duration("   ")
        
        # Invalid units
        with self.assertRaises(ValueError):
            parse_duration("1x")
        with self.assertRaises(ValueError):
            parse_duration("1 invalid")
        
        # Invalid numbers
        with self.assertRaises(ValueError):
            parse_duration("abc")
        with self.assertRaises(ValueError):
            parse_duration("1.2.3h")
        
        # Negative values
        with self.assertRaises(ValueError):
            parse_duration("-1h")
        
        # Invalid default unit
        with self.assertRaises(ValueError):
            parse_duration("60", default_unit="invalid")
        
        # Duplicate units
        with self.assertRaises(ValueError):
            parse_duration("1h 2h")
        with self.assertRaises(ValueError):
            parse_duration("1m 30 minutes")
    
    def test_parse_duration_round_trip(self):
        """Test that formatting and parsing are compatible."""
        test_values = [1, 60, 61, 3600, 3661, 86400, 90061]
        
        for seconds in test_values:
            # Test short style round-trip
            formatted_short = format_duration(seconds, style="short")
            parsed_back = parse_duration(formatted_short)
            self.assertEqual(parsed_back, seconds, 
                           f"Round-trip failed for {seconds}s -> '{formatted_short}' -> {parsed_back}s")


if __name__ == "__main__":
    unittest.main()