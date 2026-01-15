# duration_tools

Small helper library for formatting and parsing human-readable durations. It targets scripts, CI jobs, and config values where people write expressions like `"1h 30m"` but programs need exact seconds.

## Features
- Format integer seconds or `datetime.timedelta` values to short (`"1h 5m"`) or long (`"1 hour 5 minutes"`) strings.
- Parse duration expressions back into whole seconds, supporting mixed units, decimals, optional commas, and case-insensitive unit names.
- Minimal CLI with `format` and `parse` subcommands.

## Installation
The package uses only the Python standard library. You can run it directly from the repo:

```bash
python -m duration_tools.cli --help
```

## Python API

### `format_duration(seconds, style="short") -> str`
Round the numeric `seconds` to the nearest integer and format using short suffixes (`d/h/m/s`) or long words. Examples:

```python
>>> format_duration(65)
'1m 5s'
>>> format_duration(65, style="long")
'1 minute 5 seconds'
```

### `format_timedelta(delta, style="short") -> str`
Format a `datetime.timedelta` by delegating to `format_duration`.

### `parse_duration(text, default_unit="seconds") -> int`
Parse human-readable text into whole seconds. Supports units `days`, `hours`, `minutes`, `seconds` and common aliases (`d`, `h`, `hr`, `m`, `min`, `s`, `sec`, etc.). Tokens can be separated by spaces or commas; decimals are allowed. Raises `ValueError` for unknown units, empty input, or extra unparseable text.

```python
>>> parse_duration("1h 30m")
5400
>>> parse_duration("2.5 hours")
9000
>>> parse_duration("45", default_unit="minutes")
2700
```

## CLI
Run via the module entry point:

```bash
python -m duration_tools.cli format 90
# -> "1m 30s"

python -m duration_tools.cli parse "1h 30m"
# -> 5400

# Read from stdin when the text is omitted or set to '-'
echo "90m" | python -m duration_tools.cli parse -
# -> 5400
```

## Tests
Execute all tests from the repository root:

```bash
python run_tests.py
```

The runner prefers `pytest` if it is importable; otherwise it falls back to `unittest` discovery under `tests/`. Exit code is 0 only when all tests pass.
