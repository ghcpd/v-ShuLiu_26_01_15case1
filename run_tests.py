import sys


def main() -> int:
    """Run the test suite with pytest if available, otherwise unittest."""

    try:
        import pytest  # type: ignore
    except ImportError:
        pytest = None

    if pytest is not None:
        return pytest.main(["-q", "tests"])

    import unittest

    suite = unittest.defaultTestLoader.discover("tests")
    runner = unittest.TextTestRunner()
    result = runner.run(suite)
    return 0 if result.wasSuccessful() else 1


if __name__ == "__main__":  # pragma: no cover - script entry point
    raise SystemExit(main())
