# duration_tools

A lightweight Python library for formatting and parsing human-readable duration strings.

## Overview

`duration_tools` provides bidirectional conversion between numeric durations (in seconds) and human-readable strings like "1h 30m" or "2 days 3 hours". This makes it ideal for:

- Configuration files where humans need to specify timeouts or intervals
- CLI applications that need to accept duration inputs
- Scripts that need to display elapsed time in a readable format
- CI/CD jobs and automation tools

## Features

- **Format durations**: Convert seconds or `timedelta` objects to readable strings
- **Parse durations**: Convert human-readable strings back to seconds
- **Multiple formats**: Support for short ("1h 30m") and long ("1 hour 30 minutes") styles
- **Flexible parsing**: Handles various abbreviations, decimal values, and mixed units
- **Round-trip compatible**: Formatting and parsing work together seamlessly
- **CLI interface**: Command-line tools for both formatting and parsing
- **Zero dependencies**: Uses only Python standard library

## Installation

Currently, this is a source-only distribution. Clone or download the repository and ensure the `src/` directory is in your Python path.

## API Usage

### Formatting Durations

```python
import duration_tools

# Format seconds as readable strings
duration_tools.format_duration(60)        # "1m"
duration_tools.format_duration(3661)      # "1h 1m 1s"
duration_tools.format_duration(90061)     # "1d 1h 1m 1s"

# Long form
duration_tools.format_duration(61, style="long")  # "1 minute 1 second"

# Format timedelta objects
from datetime import timedelta
delta = timedelta(hours=2, minutes=30)
duration_tools.format_timedelta(delta)    # "2h 30m"
```

### Parsing Durations

```python
import duration_tools

# Parse various formats
duration_tools.parse_duration("1h 30m")         # 5400
duration_tools.parse_duration("2.5 hours")      # 9000  
duration_tools.parse_duration("1d 2h 3m 4s")    # 94984

# Parse bare numbers with default unit
duration_tools.parse_duration("300")            # 300 (defaults to seconds)
duration_tools.parse_duration("5", default_unit="minutes")  # 300

# Various abbreviations supported
duration_tools.parse_duration("1hr 30min 45sec")  # 5445
duration_tools.parse_duration("2 days")           # 172800
```

### Supported Units

The parser recognizes these units (case-insensitive):

- **Days**: `d`, `day`, `days`
- **Hours**: `h`, `hr`, `hrs`, `hour`, `hours`
- **Minutes**: `m`, `min`, `mins`, `minute`, `minutes`
- **Seconds**: `s`, `sec`, `secs`, `second`, `seconds`

## CLI Usage

The package provides a command-line interface through the `duration_tools.cli` module.

### Format Command

Convert seconds to human-readable format:

```bash
python -m duration_tools.cli format 3661
# Output: 1h 1m 1s

python -m duration_tools.cli format 3661 --style long
# Output: 1 hour 1 minute 1 second
```

### Parse Command

Convert human-readable duration to seconds:

```bash
python -m duration_tools.cli parse "1h 30m"
# Output: 5400

python -m duration_tools.cli parse "300" --default-unit minutes  
# Output: 18000

python -m duration_tools.cli parse "2.5 hours"
# Output: 9000
```

## Error Handling

The parser raises `ValueError` for invalid inputs:

- Empty or whitespace-only strings
- Unknown units
- Invalid numbers  
- Negative durations
- Duplicate units (e.g., "1h 2h")

## Running Tests

To run the complete test suite:

```bash
python run_tests.py
```

This script automatically uses `pytest` if available, otherwise falls back to `unittest`. All tests must pass for a successful build.

## Examples

### Round-trip Usage

```python
# Format and parse are compatible
seconds = 5461
formatted = duration_tools.format_duration(seconds)  # "1h 31m 1s"
parsed_back = duration_tools.parse_duration(formatted)  # 5461
assert parsed_back == seconds
```

### Configuration File Example

```python
import configparser
import duration_tools

config = configparser.ConfigParser()
config.read('app.conf')

# Parse timeout from config
timeout_str = config.get('server', 'timeout')  # "30s"
timeout_seconds = duration_tools.parse_duration(timeout_str)  # 30

# Use in your application
server.set_timeout(timeout_seconds)
```

### CLI Integration Example

```python
import subprocess
import duration_tools

# Parse user input via CLI
result = subprocess.run([
    'python', '-m', 'duration_tools.cli', 'parse', '1h 30m'
], capture_output=True, text=True)

if result.returncode == 0:
    seconds = int(result.stdout.strip())  # 5400
    print(f"Parsed to {seconds} seconds")
```

## License

This project is intended for educational and demonstration purposes.