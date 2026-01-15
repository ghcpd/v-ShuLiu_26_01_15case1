#!/usr/bin/env python3
"""Unified test runner for duration_tools project.

This script discovers and runs all tests in the tests/ directory.
It prefers pytest when available, otherwise falls back to unittest.
"""

import sys
import os


def main():
    """Run all tests with appropriate test framework."""
    # Add src to path so tests can import duration_tools
    src_path = os.path.join(os.path.dirname(__file__), 'src')
    if src_path not in sys.path:
        sys.path.insert(0, src_path)
    
    # Try to use pytest first
    try:
        import pytest
        print("Using pytest for test discovery and execution")
        # Run pytest on the tests directory
        exit_code = pytest.main(['tests/'])
        return exit_code
    except ImportError:
        pass
    
    # Fallback to unittest
    print("Using unittest for test discovery and execution")
    import unittest
    
    # Discover tests in the tests directory
    loader = unittest.TestLoader()
    test_dir = os.path.join(os.path.dirname(__file__), 'tests')
    suite = loader.discover(test_dir, pattern='test_*.py')
    
    # Run the tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # Return appropriate exit code
    if result.wasSuccessful():
        return 0
    else:
        return 1


if __name__ == '__main__':
    sys.exit(main())