"""Tests for duration_tools package public API."""

import unittest
import duration_tools


class TestPackageAPI(unittest.TestCase):
    """Test the public API exposed by the package."""
    
    def test_public_api_availability(self):
        """Test that all expected functions are available."""
        self.assertTrue(hasattr(duration_tools, 'format_duration'))
        self.assertTrue(hasattr(duration_tools, 'format_timedelta'))
        self.assertTrue(hasattr(duration_tools, 'parse_duration'))
        
        # Test that they are callable
        self.assertTrue(callable(duration_tools.format_duration))
        self.assertTrue(callable(duration_tools.format_timedelta))
        self.assertTrue(callable(duration_tools.parse_duration))
    
    def test_public_api_functionality(self):
        """Test basic functionality through the public API."""
        # Test format_duration
        self.assertEqual(duration_tools.format_duration(60), "1m")
        self.assertEqual(duration_tools.format_duration(3661), "1h 1m 1s")
        
        # Test parse_duration
        self.assertEqual(duration_tools.parse_duration("1m"), 60)
        self.assertEqual(duration_tools.parse_duration("1h 1m 1s"), 3661)
    
    def test_round_trip_compatibility(self):
        """Test round-trip compatibility between format and parse."""
        test_values = [60, 3661, 86461]  # 1m, 1h1m1s, 1d1m1s
        
        for seconds in test_values:
            formatted = duration_tools.format_duration(seconds)
            parsed_back = duration_tools.parse_duration(formatted)
            self.assertEqual(parsed_back, seconds,
                           f"Round-trip failed: {seconds} -> {formatted} -> {parsed_back}")


if __name__ == "__main__":
    unittest.main()