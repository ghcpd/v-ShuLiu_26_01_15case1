# duration_tools

A lightweight Python library for formatting and parsing human-readable duration strings.

## Overview

`duration_tools` provides bidirectional conversion between numeric durations (in seconds) and human-readable strings like `"1h 30m"` or `"2 hours 15 minutes"`. It's ideal for:

- Configuration files where humans write `"30m"` but programs need `1800` seconds
- CLI tools that accept duration arguments
- Logging and displaying elapsed time
- CI/CD job timeouts and scheduling

## Features

- **Format durations**: Convert seconds to readable strings (`3661` → `"1h 1m 1s"`)
- **Parse durations**: Convert readable strings back to seconds (`"1h 30m"` → `5400`)
- **Multiple styles**: Short (`1h 30m`) or long (`1 hour 30 minutes`)
- **Flexible parsing**: Accepts various formats, units, decimals, and mixed styles
- **CLI interface**: Command-line tools for both formatting and parsing
- **Zero dependencies**: Uses only the Python standard library
- **Python 3.8+ compatible**: Works on Windows, macOS, and Linux

## Installation

Clone the repository and install in development mode:

```bash
git clone <repository-url>
cd duration_tools
pip install -e .
```

Or simply add the `src` directory to your Python path.

## API Reference

### `format_duration(seconds, style="short") -> str`

Formats a numeric duration (in seconds) into a human-readable string.

**Parameters:**
- `seconds` (int | float): Duration in seconds. Floats are rounded to the nearest integer.
- `style` (str): Output style - `"short"` (default) or `"long"`.

**Returns:** A formatted duration string.

**Examples:**
```python
from duration_tools import format_duration

format_duration(3661)                    # "1h 1m 1s"
format_duration(3661, style="long")      # "1 hour 1 minute 1 second"
format_duration(5400)                    # "1h 30m"
format_duration(86400)                   # "1d"
format_duration(0)                       # "0s"
format_duration(90061)                   # "1d 1h 1m 1s"
```

### `format_timedelta(delta, style="short") -> str`

Formats a `datetime.timedelta` object using `format_duration`.

**Parameters:**
- `delta` (datetime.timedelta): The timedelta to format.
- `style` (str): Output style - `"short"` (default) or `"long"`.

**Returns:** A formatted duration string.

**Examples:**
```python
from datetime import timedelta
from duration_tools import format_timedelta

format_timedelta(timedelta(hours=1, minutes=30))        # "1h 30m"
format_timedelta(timedelta(days=2, hours=5), "long")    # "2 days 5 hours"
```

### `parse_duration(text, *, default_unit="seconds") -> int`

Parses a human-readable duration string into a number of seconds.

**Parameters:**
- `text` (str): The duration expression to parse (e.g., `"1h 30m"`, `"2.5 hours"`).
- `default_unit` (str, keyword-only): Unit to assume for bare numbers without units. Options: `"seconds"` (default), `"minutes"`, `"hours"`, `"days"`.

**Returns:** The parsed duration as an integer (whole seconds).

**Raises:** `ValueError` if the text cannot be parsed.

**Supported Formats:**
- Short forms: `"1h"`, `"30m"`, `"45s"`, `"2d"`
- Long forms: `"1 hour"`, `"30 minutes"`, `"45 seconds"`, `"2 days"`
- Compound: `"1h 30m"`, `"1h30m"`, `"1 hour 30 minutes"`
- Decimals: `"1.5h"` (90 minutes), `"2.5 hours"`
- Bare numbers: `"90"` (interpreted using `default_unit`)
- Mixed: `"1 hour 30m 15 seconds"`

**Recognized Units (case-insensitive):**
| Unit    | Accepted Forms                     |
|---------|-------------------------------------|
| Days    | `d`, `day`, `days`                  |
| Hours   | `h`, `hr`, `hrs`, `hour`, `hours`   |
| Minutes | `m`, `min`, `mins`, `minute`, `minutes` |
| Seconds | `s`, `sec`, `secs`, `second`, `seconds` |

**Examples:**
```python
from duration_tools import parse_duration

parse_duration("1h 30m")           # 5400
parse_duration("2.5 hours")        # 9000
parse_duration("1d 2h 30m 15s")    # 95415
parse_duration("90")               # 90 (default: seconds)
parse_duration("5", default_unit="minutes")  # 300
parse_duration("1.5", default_unit="hours")  # 5400
```

## CLI Usage

The library provides a command-line interface with two subcommands: `format` and `parse`.

### Format Command

Convert seconds to a human-readable duration string.

```bash
python -m duration_tools.cli format <seconds> [--style short|long]
```

**Examples:**
```bash
python -m duration_tools.cli format 3661
# Output: 1h 1m 1s

python -m duration_tools.cli format 3661 --style long
# Output: 1 hour 1 minute 1 second

python -m duration_tools.cli format 5400
# Output: 1h 30m
```

### Parse Command

Convert a human-readable duration string to seconds.

```bash
python -m duration_tools.cli parse "<duration>" [--default-unit seconds|minutes|hours]
```

**Examples:**
```bash
python -m duration_tools.cli parse "1h 30m"
# Output: 5400

python -m duration_tools.cli parse "2.5 hours"
# Output: 9000

python -m duration_tools.cli parse "5" --default-unit minutes
# Output: 300

python -m duration_tools.cli parse "1d 2h 30m 15s"
# Output: 95415
```

### Exit Codes

- `0`: Success
- `1`: Error (invalid input, parsing failure, etc.)

## Round-Trip Behavior

The library is designed so that formatting and then parsing returns the original value:

```python
from duration_tools import format_duration, parse_duration

seconds = 5400
formatted = format_duration(seconds)  # "1h 30m"
parsed = parse_duration(formatted)     # 5400
assert parsed == seconds  # True
```

## Running Tests

The project includes a unified test entry script that runs all tests:

```bash
python run_tests.py
```

This script:
- Uses **pytest** if installed (with verbose output)
- Falls back to **unittest** discovery if pytest is not available
- Returns exit code `0` only if all tests pass

### Test Coverage

Tests cover:
- Basic parsing (all units, short and long forms)
- Compound durations
- Decimal values
- Case insensitivity
- Whitespace handling
- Default unit behavior
- Error cases (empty, invalid, unrecognized units)
- Backward compatibility of formatting functions
- Round-trip behavior (format → parse)
- CLI subcommands

## Project Structure

```
duration_tools/
├── src/
│   └── duration_tools/
│       ├── __init__.py      # Package entry point, exports public API
│       ├── formatter.py     # format_duration, format_timedelta, parse_duration
│       └── cli.py           # CLI with format and parse subcommands
├── tests/
│   ├── __init__.py
│   ├── test_parse_duration.py   # Tests for parse_duration
│   ├── test_format_duration.py  # Tests for formatting functions
│   ├── test_cli.py              # Tests for CLI subcommands
│   └── test_roundtrip.py        # Round-trip tests
├── run_tests.py             # Unified test entry script
└── README.md                # This file
```

## License

This project is provided as-is for educational and practical use.
