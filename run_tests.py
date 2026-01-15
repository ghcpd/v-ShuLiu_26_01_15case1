#!/usr/bin/env python
"""Unified test entry script for duration_tools.

This script discovers and runs all tests in the tests/ directory.
It prefers pytest when available, otherwise falls back to unittest discovery.

Usage:
    python run_tests.py

Exit codes:
    0 - All tests passed
    Non-zero - One or more tests failed or an error occurred
"""

import sys
from pathlib import Path

# Ensure the src directory is in the path for imports
src_path = Path(__file__).parent / "src"
sys.path.insert(0, str(src_path))


def run_with_pytest():
    """Run tests using pytest."""
    import pytest

    # Run pytest with the tests directory
    tests_dir = Path(__file__).parent / "tests"
    return pytest.main([str(tests_dir), "-v"])


def run_with_unittest():
    """Run tests using unittest discovery."""
    import unittest

    # Discover and run tests
    tests_dir = Path(__file__).parent / "tests"
    loader = unittest.TestLoader()
    suite = loader.discover(str(tests_dir), pattern="test_*.py")

    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)

    # Return 0 if all tests passed, 1 otherwise
    return 0 if result.wasSuccessful() else 1


def main():
    """Run tests using pytest if available, otherwise unittest."""
    try:
        import pytest  # noqa: F401
        print("Using pytest for test discovery and execution.")
        return run_with_pytest()
    except ImportError:
        print("pytest not found, falling back to unittest.")
        return run_with_unittest()


if __name__ == "__main__":
    sys.exit(main())
