"""Tests for duration_tools.cli module."""

import unittest
import subprocess
import sys
from io import StringIO
from unittest.mock import patch

from duration_tools.cli import main


class TestCLI(unittest.TestCase):
    """Test CLI functionality."""
    
    def test_format_command_basic(self):
        """Test basic format command functionality."""
        # Test with stdout capture
        with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
            result = main(["format", "60"])
            self.assertEqual(result, 0)
            self.assertEqual(mock_stdout.getvalue().strip(), "1m")
    
    def test_format_command_with_style(self):
        """Test format command with different styles."""
        with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
            result = main(["format", "3661", "--style", "long"])
            self.assertEqual(result, 0)
            self.assertEqual(mock_stdout.getvalue().strip(), "1 hour 1 minute 1 second")
        
        with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
            result = main(["format", "3661", "--style", "short"])
            self.assertEqual(result, 0)
            self.assertEqual(mock_stdout.getvalue().strip(), "1h 1m 1s")
    
    def test_parse_command_basic(self):
        """Test basic parse command functionality."""
        with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
            result = main(["parse", "1h 30m"])
            self.assertEqual(result, 0)
            self.assertEqual(mock_stdout.getvalue().strip(), "5400")
    
    def test_parse_command_with_default_unit(self):
        """Test parse command with different default units."""
        with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
            result = main(["parse", "60", "--default-unit", "minutes"])
            self.assertEqual(result, 0)
            self.assertEqual(mock_stdout.getvalue().strip(), "3600")
        
        with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
            result = main(["parse", "1", "--default-unit", "hours"])
            self.assertEqual(result, 0)
            self.assertEqual(mock_stdout.getvalue().strip(), "3600")
    
    def test_parse_command_error_handling(self):
        """Test parse command error handling."""
        with patch('sys.stderr', new_callable=StringIO) as mock_stderr:
            result = main(["parse", "invalid"])
            self.assertEqual(result, 1)
            self.assertIn("Error parsing duration", mock_stderr.getvalue())
        
        with patch('sys.stderr', new_callable=StringIO) as mock_stderr:
            result = main(["parse", "1x"])
            self.assertEqual(result, 1)
            self.assertIn("Error parsing duration", mock_stderr.getvalue())
    
    def test_parse_command_various_formats(self):
        """Test parse command with various valid formats."""
        test_cases = [
            ("1h", "3600"),
            ("30m", "1800"),
            ("1h 30m", "5400"),
            ("2.5 hours", "9000"),
            ("1d 2h 3m 4s", "93784"),
            ("60", "60"),  # default unit is seconds
        ]
        
        for input_text, expected_output in test_cases:
            with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
                result = main(["parse", input_text])
                self.assertEqual(result, 0, f"Failed for input: {input_text}")
                self.assertEqual(mock_stdout.getvalue().strip(), expected_output)


class TestCLIIntegration(unittest.TestCase):
    """Test CLI through subprocess for full integration testing."""
    
    def test_cli_format_via_subprocess(self):
        """Test CLI format command via subprocess."""
        import os
        env = os.environ.copy()
        src_path = os.path.join("c:\\Users\\v-shuliu1\\test\\0115-1\\Claude-sonnet-4.5", "src")
        env["PYTHONPATH"] = src_path
        
        result = subprocess.run(
            [sys.executable, "-m", "duration_tools.cli", "format", "3661"],
            capture_output=True,
            text=True,
            env=env,
            cwd="c:\\Users\\v-shuliu1\\test\\0115-1\\Claude-sonnet-4.5"
        )
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout.strip(), "1h 1m 1s")
    
    def test_cli_parse_via_subprocess(self):
        """Test CLI parse command via subprocess."""
        import os
        env = os.environ.copy()
        src_path = os.path.join("c:\\Users\\v-shuliu1\\test\\0115-1\\Claude-sonnet-4.5", "src")
        env["PYTHONPATH"] = src_path
        
        result = subprocess.run(
            [sys.executable, "-m", "duration_tools.cli", "parse", "1h 30m"],
            capture_output=True,
            text=True,
            env=env,
            cwd="c:\\Users\\v-shuliu1\\test\\0115-1\\Claude-sonnet-4.5"
        )
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout.strip(), "5400")
    
    def test_cli_parse_error_via_subprocess(self):
        """Test CLI parse command error via subprocess."""
        import os
        env = os.environ.copy()
        src_path = os.path.join("c:\\Users\\v-shuliu1\\test\\0115-1\\Claude-sonnet-4.5", "src")
        env["PYTHONPATH"] = src_path
        
        result = subprocess.run(
            [sys.executable, "-m", "duration_tools.cli", "parse", "invalid"],
            capture_output=True,
            text=True,
            env=env,
            cwd="c:\\Users\\v-shuliu1\\test\\0115-1\\Claude-sonnet-4.5"
        )
        self.assertEqual(result.returncode, 1)
        self.assertIn("Error parsing duration", result.stderr)


if __name__ == "__main__":
    unittest.main()