import datetime
import re
from typing import Union


Number = Union[int, float]


# Shared unit definitions for both formatting and parsing
_UNIT_SECONDS = (
    ("day", 24 * 60 * 60),
    ("hour", 60 * 60),
    ("minute", 60),
    ("second", 1),
)

# Mapping from various unit representations to seconds
# Supports: full names, plurals, and short forms (case-insensitive)
_PARSE_UNIT_MAP = {
    # Days
    "d": 24 * 60 * 60,
    "day": 24 * 60 * 60,
    "days": 24 * 60 * 60,
    # Hours
    "h": 60 * 60,
    "hr": 60 * 60,
    "hrs": 60 * 60,
    "hour": 60 * 60,
    "hours": 60 * 60,
    # Minutes
    "m": 60,
    "min": 60,
    "mins": 60,
    "minute": 60,
    "minutes": 60,
    # Seconds
    "s": 1,
    "sec": 1,
    "secs": 1,
    "second": 1,
    "seconds": 1,
}

# Default unit mapping for the default_unit parameter
_DEFAULT_UNIT_SECONDS = {
    "seconds": 1,
    "minutes": 60,
    "hours": 60 * 60,
    "days": 24 * 60 * 60,
}

# Regex pattern to match number-unit pairs
# Matches: "1h", "1.5 hours", "30m", "2.5 minutes", etc.
_DURATION_PATTERN = re.compile(
    r"([+-]?\d+(?:\.\d+)?)\s*([a-zA-Z]+)",
    re.IGNORECASE
)

# Pattern for bare numbers (no unit)
_BARE_NUMBER_PATTERN = re.compile(r"^[+-]?\d+(?:\.\d+)?$")


def _format_parts(total_seconds: int):
    """Break total seconds into (name, value) parts.

    This is a simple helper used by the existing formatting API.
    The exact semantics are not strictly specified here; tests written
    by the challenge solver should define the expected behavior.
    """

    remaining = int(total_seconds)
    for name, size in _UNIT_SECONDS:
        if remaining >= size:
            value, remaining = divmod(remaining, size)
            yield name, value


def format_duration(seconds: Number, style: str = "short") -> str:
    """Format a numeric duration in seconds into a human-readable string.

    Parameters
    ----------
    seconds:
        Duration expressed in seconds (integer or float). Fractions are
        rounded to the nearest integer for display purposes.
    style:
        Either "short" (default, e.g. "1h 5m") or "long" (e.g.
        "1 hour 5 minutes").
    """

    total_seconds = int(round(float(seconds)))
    if total_seconds <= 0:
        return "0s" if style == "short" else "0 seconds"

    parts = list(_format_parts(total_seconds))
    if not parts:
        return "0s" if style == "short" else "0 seconds"

    if style not in {"short", "long"}:
        raise ValueError(f"Unsupported style: {style!r}")

    chunks = []
    for name, value in parts:
        if style == "short":
            suffix = name[0]  # d/h/m/s
            chunks.append(f"{value}{suffix}")
        else:
            label = name if value == 1 else name + "s"
            chunks.append(f"{value} {label}")

    return " ".join(chunks)


def format_timedelta(delta: datetime.timedelta, style: str = "short") -> str:
    """Format a :class:`datetime.timedelta` using :func:`format_duration`."""

    total_seconds = int(delta.total_seconds())
    return format_duration(total_seconds, style=style)


def parse_duration(text: str, *, default_unit: str = "seconds") -> int:
    """Parse a human-readable duration string into a number of seconds.

    Supports various formats:
    - Short forms: "1h", "30m", "1h30m", "1h 30m 15s"
    - Long forms: "1 hour", "30 minutes", "2.5 hours"
    - Mixed: "1 day 2h 30 minutes"
    - Decimals: "1.5h" (90 minutes), "2.5 hours"
    - Bare numbers: "90" (interpreted using default_unit)

    Unit recognition (case-insensitive):
    - Days: d, day, days
    - Hours: h, hr, hrs, hour, hours
    - Minutes: m, min, mins, minute, minutes
    - Seconds: s, sec, secs, second, seconds

    Parameters
    ----------
    text:
        Human-entered duration expression, e.g. "1h 30m" or "2.5 hours".
    default_unit:
        Unit to assume when the string contains a bare number with no
        explicit unit. Expected values: "seconds", "minutes", "hours",
        "days".

    Returns
    -------
    int
        The parsed duration in whole seconds (rounded to nearest integer).

    Raises
    ------
    ValueError
        If the text is empty, contains unrecognized units, or has no
        valid duration components.
    """
    if not isinstance(text, str):
        raise ValueError("Input must be a string")

    # Strip and normalize whitespace
    text = text.strip()

    if not text:
        raise ValueError("Empty duration string")

    # Handle bare number case (no unit specified)
    if _BARE_NUMBER_PATTERN.match(text):
        try:
            value = float(text)
        except ValueError:
            raise ValueError(f"Invalid number: {text!r}")

        if default_unit not in _DEFAULT_UNIT_SECONDS:
            raise ValueError(
                f"Unsupported default_unit: {default_unit!r}. "
                f"Expected one of: {', '.join(sorted(_DEFAULT_UNIT_SECONDS.keys()))}"
            )

        total_seconds = value * _DEFAULT_UNIT_SECONDS[default_unit]
        return int(round(total_seconds))

    # Find all number-unit pairs
    matches = _DURATION_PATTERN.findall(text)

    if not matches:
        raise ValueError(f"Cannot parse duration: {text!r}")

    total_seconds = 0.0

    for value_str, unit in matches:
        try:
            value = float(value_str)
        except ValueError:
            raise ValueError(f"Invalid number: {value_str!r}")

        unit_lower = unit.lower()
        if unit_lower not in _PARSE_UNIT_MAP:
            raise ValueError(
                f"Unrecognized unit: {unit!r}. "
                f"Supported units: d, h, m, s (or full names like day, hour, minute, second)"
            )

        total_seconds += value * _PARSE_UNIT_MAP[unit_lower]

    # Validate that we matched all non-whitespace content
    # Build what we expect to have matched
    reconstructed = ""
    remaining = text
    for value_str, unit in matches:
        # Find this match in remaining and check nothing unexpected before it
        pattern = re.compile(
            r"^\s*" + re.escape(value_str) + r"\s*" + re.escape(unit),
            re.IGNORECASE
        )
        match = pattern.match(remaining)
        if match:
            remaining = remaining[match.end():]
        else:
            # Try to find it anywhere (shouldn't happen in normal cases)
            break

    # Check if there's unmatched content (excluding whitespace)
    remaining = remaining.strip()
    if remaining:
        # Check if remaining content contains anything other than
        # already-matched patterns
        leftover_check = _DURATION_PATTERN.sub("", text).strip()
        if leftover_check:
            raise ValueError(
                f"Unexpected content in duration string: {leftover_check!r}"
            )

    return int(round(total_seconds))
