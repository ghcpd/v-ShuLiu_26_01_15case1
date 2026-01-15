# duration_tools

A lightweight Python library for formatting and parsing human-readable duration strings. Uses only the Python standard library and works on Python 3.8+.

## Features

- **Format durations**: Convert integer seconds or `datetime.timedelta` objects into human-readable strings like `"1h 30m"` or `"1 hour 30 minutes"`.
- **Parse durations**: Convert human-readable duration strings back into integer seconds.
- **Bidirectional**: Format and parse operations are round-trip compatible.
- **CLI interface**: Command-line tools for formatting and parsing durations.

## Installation

This library is a single-package Python module. Copy the `src/duration_tools` directory to your project, or install in development mode:

```bash
pip install -e .
```

## API Reference

### `format_duration(seconds, style="short")`

Format a numeric duration in seconds into a human-readable string.

**Parameters:**
- `seconds` (int or float): Duration expressed in seconds. Fractions are rounded to the nearest integer.
- `style` (str): Either `"short"` (default, e.g., `"1h 5m"`) or `"long"` (e.g., `"1 hour 5 minutes"`).

**Returns:** A human-readable duration string.

**Examples:**
```python
from duration_tools import format_duration

format_duration(3600)              # "1h"
format_duration(5400)              # "1h 30m"
format_duration(93784)             # "1d 2h 3m 4s"
format_duration(3600, style="long")  # "1 hour"
format_duration(5400, style="long")  # "1 hour 30 minutes"
```

### `format_timedelta(delta, style="short")`

Format a `datetime.timedelta` object using `format_duration`.

**Parameters:**
- `delta` (datetime.timedelta): The timedelta to format.
- `style` (str): Either `"short"` or `"long"`.

**Returns:** A human-readable duration string.

**Examples:**
```python
from datetime import timedelta
from duration_tools import format_timedelta

format_timedelta(timedelta(hours=1, minutes=30))  # "1h 30m"
format_timedelta(timedelta(days=2), style="long")  # "2 days"
```

### `parse_duration(text, *, default_unit="seconds")`

Parse a human-readable duration string into integer seconds.

**Parameters:**
- `text` (str): Duration expression to parse. Supports various formats (see below).
- `default_unit` (str): Unit to assume for bare numbers. One of `"seconds"`, `"minutes"`, `"hours"`, or `"days"`.

**Returns:** The parsed duration in whole seconds (int), rounded to the nearest integer.

**Raises:** `ValueError` if the text cannot be parsed or contains invalid values.

**Supported Formats:**
- Short units: `"1h"`, `"30m"`, `"45s"`, `"2d"`
- Long units: `"1 hour"`, `"30 minutes"`, `"45 seconds"`, `"2 days"`
- Combined: `"1h 30m"`, `"1 hour 30 minutes"`, `"1d 2h 3m 4s"`
- Decimals: `"1.5h"`, `"2.5 hours"`
- Bare numbers: `"90"` (uses default_unit)
- Case insensitive: `"1H 30M"` equals `"1h 30m"`

**Unit Aliases:**
| Unit    | Accepted Forms                        |
|---------|---------------------------------------|
| Seconds | `s`, `sec`, `secs`, `second`, `seconds` |
| Minutes | `m`, `min`, `mins`, `minute`, `minutes` |
| Hours   | `h`, `hr`, `hrs`, `hour`, `hours`       |
| Days    | `d`, `day`, `days`                      |

**Examples:**
```python
from duration_tools import parse_duration

parse_duration("1h 30m")           # 5400
parse_duration("2.5 hours")        # 9000
parse_duration("1d 2h 3m 4s")      # 93784
parse_duration("90", default_unit="minutes")  # 5400
parse_duration("1 hour 30 minutes")  # 5400
```

## CLI Usage

The library includes a command-line interface with two subcommands: `format` and `parse`.

### Format Subcommand

Convert seconds to a human-readable duration string.

```bash
python -m duration_tools.cli format SECONDS [--style {short,long}]
```

**Examples:**
```bash
python -m duration_tools.cli format 3600
# Output: 1h

python -m duration_tools.cli format 5400 --style long
# Output: 1 hour 30 minutes
```

### Parse Subcommand

Convert a human-readable duration string to seconds.

```bash
python -m duration_tools.cli parse TEXT [--default-unit {seconds,minutes,hours}]
```

**Examples:**
```bash
python -m duration_tools.cli parse "1h 30m"
# Output: 5400

python -m duration_tools.cli parse "90" --default-unit minutes
# Output: 5400

python -m duration_tools.cli parse "2.5 hours"
# Output: 9000
```

**Exit Codes:**
- `0`: Success
- `1`: Parse error (invalid input)

## Running Tests

A unified test entry script is provided at the repository root. Run all tests with:

```bash
python run_tests.py
```

This script:
- Uses **pytest** if it's installed (recommended for detailed output)
- Falls back to **unittest** discovery if pytest is not available
- Returns exit code `0` only if all tests pass
- Returns a non-zero exit code if any test fails

### Installing pytest (optional)

For better test output, install pytest:

```bash
pip install pytest
```

## Project Structure

```
├── src/
│   └── duration_tools/
│       ├── __init__.py      # Package entry point, exports public API
│       ├── formatter.py     # Core formatting and parsing functions
│       └── cli.py           # Command-line interface
├── tests/
│   ├── __init__.py
│   ├── test_formatter.py    # Tests for format/parse functions
│   └── test_cli.py          # Tests for CLI subcommands
├── run_tests.py             # Unified test entry script
└── README.md                # This file
```

## Compatibility

- **Python**: 3.8+
- **Platform**: Windows, macOS, Linux
- **Dependencies**: None (standard library only)

## License

This project is provided as-is for educational and utility purposes.
