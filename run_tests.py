#!/usr/bin/env python
"""Unified test entry script for duration_tools.

This script discovers and runs all tests under the tests/ directory.
It uses pytest if available, otherwise falls back to unittest discovery.

Usage:
    python run_tests.py

Exit codes:
    0 - All tests passed
    Non-zero - One or more tests failed or an error occurred
"""

import sys
import os


def main():
    """Run the test suite using pytest or unittest."""
    # Ensure the src directory is in the path for imports
    src_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "src")
    if src_path not in sys.path:
        sys.path.insert(0, src_path)

    # Determine the tests directory
    tests_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tests")

    # Try pytest first
    try:
        import pytest
        print("Using pytest for test discovery and execution.")
        # Run pytest with the tests directory
        exit_code = pytest.main([tests_dir, "-v"])
        return exit_code
    except ImportError:
        pass

    # Fall back to unittest
    print("pytest not available, using unittest for test discovery and execution.")
    import unittest

    # Discover and run tests
    loader = unittest.TestLoader()
    suite = loader.discover(tests_dir, pattern="test_*.py")

    # Run with verbosity
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)

    # Return appropriate exit code
    if result.wasSuccessful():
        return 0
    else:
        return 1


if __name__ == "__main__":
    sys.exit(main())
