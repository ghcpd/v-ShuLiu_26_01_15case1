import datetime
from typing import Union


Number = Union[int, float]


_UNIT_SECONDS = (
    ("day", 24 * 60 * 60),
    ("hour", 60 * 60),
    ("minute", 60),
    ("second", 1),
)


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


_UNIT_ALIASES = {
    # Seconds
    "s": 1,
    "sec": 1,
    "secs": 1,
    "second": 1,
    "seconds": 1,
    # Minutes
    "m": 60,
    "min": 60,
    "mins": 60,
    "minute": 60,
    "minutes": 60,
    # Hours
    "h": 3600,
    "hr": 3600,
    "hrs": 3600,
    "hour": 3600,
    "hours": 3600,
    # Days
    "d": 86400,
    "day": 86400,
    "days": 86400,
}


_DEFAULT_UNIT_MAP = {
    "seconds": 1,
    "minutes": 60,
    "hours": 3600,
    "days": 86400,
}


def parse_duration(text: str, *, default_unit: str = "seconds") -> int:
    """Parse a human-readable duration string into a number of seconds.

    Supports various formats:
    - Combined units: "1h 30m", "2d 5h 30m 15s"
    - Long form: "1 hour 30 minutes", "2 days"
    - Short form: "1h", "30m", "90s"
    - Decimal values: "1.5h", "2.5 hours"
    - Bare numbers: "90" (uses default_unit)
    - Case insensitive: "1H 30M" == "1h 30m"

    Parameters
    ----------
    text:
        Human-entered duration expression, e.g. "1h 30m" or "2.5 hours".
    default_unit:
        Unit to assume when the string contains a bare number with no
        explicit unit. Expected values include "seconds", "minutes",
        "hours", or "days".

    Returns
    -------
    int
        The parsed duration in whole seconds (rounded to nearest integer).

    Raises
    ------
    ValueError
        If the text cannot be parsed or contains invalid values.
    """
    import re

    if default_unit not in _DEFAULT_UNIT_MAP:
        raise ValueError(
            f"Invalid default_unit: {default_unit!r}. "
            f"Expected one of: {', '.join(_DEFAULT_UNIT_MAP.keys())}"
        )

    text = text.strip()
    if not text:
        raise ValueError("Empty duration string")

    # Try to parse as a bare number first
    try:
        bare_value = float(text)
        return int(round(bare_value * _DEFAULT_UNIT_MAP[default_unit]))
    except ValueError:
        pass

    # Pattern to match number + optional unit
    # Matches: "1h", "1.5 hours", "30", "2.5m", etc.
    pattern = r"([+-]?\d+(?:\.\d+)?)\s*([a-zA-Z]*)"

    total_seconds = 0.0
    found_any = False
    pos = 0
    original_text = text
    text_lower = text.lower()

    while pos < len(text_lower):
        # Skip whitespace and commas
        while pos < len(text_lower) and text_lower[pos] in " \t,":
            pos += 1
        if pos >= len(text_lower):
            break

        match = re.match(pattern, text_lower[pos:])
        if not match or not match.group(0).strip():
            remaining = text_lower[pos:].strip()
            if remaining:
                raise ValueError(
                    f"Cannot parse duration: unexpected input at {original_text[pos:]!r}"
                )
            break

        num_str = match.group(1)
        unit_str = match.group(2).strip()

        try:
            value = float(num_str)
        except ValueError:
            raise ValueError(f"Invalid number: {num_str!r}")

        if value < 0:
            raise ValueError(f"Negative duration values are not allowed: {num_str}")

        if unit_str:
            if unit_str not in _UNIT_ALIASES:
                raise ValueError(f"Unknown unit: {unit_str!r}")
            multiplier = _UNIT_ALIASES[unit_str]
        else:
            # Bare number within a compound expression - use default unit
            multiplier = _DEFAULT_UNIT_MAP[default_unit]

        total_seconds += value * multiplier
        found_any = True
        pos += len(match.group(0))

    if not found_any:
        raise ValueError(f"Cannot parse duration: {original_text!r}")

    return int(round(total_seconds))

    raise NotImplementedError(
        "parse_duration is not implemented in the baseline project. "
        "Implement it as part of the new feature."
    )
