import datetime
import re
from typing import Union


Number = Union[int, float]


_UNIT_SECONDS = (
    ("day", 24 * 60 * 60),
    ("hour", 60 * 60),
    ("minute", 60),
    ("second", 1),
)

# Mapping for parsing: unit name/abbreviation -> seconds multiplier
_PARSE_UNITS = {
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

_DEFAULT_UNIT_MULTIPLIERS = {
    "seconds": 1,
    "minutes": 60,
    "hours": 60 * 60,
}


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

    This function supports various duration formats including:
    - Individual units: "30s", "5m", "2h", "1d"  
    - Multiple units: "1h 30m", "2d 3h 45m 20s"
    - Long form: "1 hour", "30 minutes", "2 days"
    - Decimal values: "1.5h", "2.5 minutes"
    - Bare numbers (uses default_unit): "300" -> 300 seconds (if default_unit="seconds")

    Parameters
    ----------
    text:
        Human-entered duration expression, e.g. "1h 30m" or "2.5 hours".
    default_unit:
        Unit to assume when the string contains a bare number with no
        explicit unit. Expected values include "seconds", "minutes", or "hours".

    Returns
    -------
    int
        The parsed duration in whole seconds.

    Raises
    ------
    ValueError
        If the text cannot be parsed or contains invalid units/values.
    """
    if not text or not text.strip():
        raise ValueError("Empty duration string")
    
    text = text.strip().lower()
    
    # Check for bare number (no units)
    try:
        # Try to parse as a simple float
        bare_value = float(text)
        if default_unit not in _DEFAULT_UNIT_MULTIPLIERS:
            raise ValueError(f"Invalid default unit: {default_unit}")
        total_seconds = bare_value * _DEFAULT_UNIT_MULTIPLIERS[default_unit]
        return int(round(total_seconds))
    except ValueError:
        pass  # Not a bare number, continue with unit parsing
    
    # Use a more flexible regex that handles spaces between numbers and units
    # This matches patterns like: "1h", "1 h", "1 hour", "2.5 minutes", etc.
    pattern = r'(\d+(?:\.\d+)?)\s*([a-zA-Z]+)'
    matches = re.findall(pattern, text)
    
    if not matches:
        # If no matches found with units, maybe it's a bare number
        # But we already handled that case above, so this is an error
        raise ValueError(f"No valid duration components found in: {text!r}")
    
    # Validate that all characters in the input were consumed by our matches
    # to catch things like "1.2.3h" where only "2.3h" would match
    text_copy = text
    for value_str, unit_str in matches:
        # Create the pattern that would have been matched
        for possible_spacing in [f"{value_str}{unit_str}", f"{value_str} {unit_str}"]:
            if possible_spacing in text_copy:
                text_copy = text_copy.replace(possible_spacing, "", 1)
                break
    
    # Remove any remaining whitespace
    remaining = text_copy.strip()
    if remaining:
        # Any remaining characters suggest malformed input
        raise ValueError(f"Invalid characters in duration: {text!r}")
    
    total_seconds = 0
    used_units = set()
    
    for value_str, unit_str in matches:
        # Check for invalid decimal patterns like "1.2.3"
        if value_str.count('.') > 1:
            raise ValueError(f"Invalid number format: {value_str!r}")
            
        try:
            value = float(value_str)
        except ValueError:
            raise ValueError(f"Invalid number: {value_str!r}")
        
        if value < 0:
            raise ValueError(f"Negative duration values not supported: {value}")
        
        unit_str = unit_str.strip()
        if unit_str not in _PARSE_UNITS:
            raise ValueError(f"Unknown unit: {unit_str!r}")
        multiplier = _PARSE_UNITS[unit_str]
        
        # Check for duplicate units (e.g., "1h 2h")
        unit_type = _get_unit_type(unit_str)
        if unit_type in used_units:
            raise ValueError(f"Duplicate unit type in duration: {unit_str!r}")
        used_units.add(unit_type)
        
        total_seconds += value * multiplier
    
    return int(round(total_seconds))


def _get_unit_type(unit: str) -> str:
    """Get the canonical unit type for duplicate checking."""
    if unit in ("d", "day", "days"):
        return "day"
    elif unit in ("h", "hr", "hrs", "hour", "hours"):
        return "hour"
    elif unit in ("m", "min", "mins", "minute", "minutes"):
        return "minute" 
    elif unit in ("s", "sec", "secs", "second", "seconds"):
        return "second"
    else:
        return unit  # fallback
