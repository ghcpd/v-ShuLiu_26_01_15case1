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

_UNIT_BASE = {name: seconds for name, seconds in _UNIT_SECONDS}

_UNIT_ALIASES = {
    # Days
    "d": "day",
    "day": "day",
    "days": "day",
    # Hours
    "h": "hour",
    "hr": "hour",
    "hrs": "hour",
    "hour": "hour",
    "hours": "hour",
    # Minutes
    "m": "minute",
    "min": "minute",
    "mins": "minute",
    "minute": "minute",
    "minutes": "minute",
    # Seconds
    "s": "second",
    "sec": "second",
    "secs": "second",
    "second": "second",
    "seconds": "second",
}

_TOKEN_RE = re.compile(r"(?P<value>[+-]?\d+(?:\.\d+)?)(?:\s*)(?P<unit>[a-zA-Z]+)")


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
    """Parse a human-readable duration string into whole seconds.

    Examples
    --------
    >>> parse_duration("1h 30m")
    5400
    >>> parse_duration("2.5 hours")
    9000
    >>> parse_duration("45", default_unit="minutes")
    2700

    Parameters
    ----------
    text:
        Duration expression containing one or more number+unit tokens,
        e.g. "1h 30m" or "2.5 hours". Tokens may be separated by
        whitespace or commas and are case-insensitive.
    default_unit:
        Unit to assume when *text* contains a bare number with no
        explicit unit. Must be one of the recognized units (e.g.
        "seconds", "minutes", "hours", "days"). Defaults to
        "seconds".

    Returns
    -------
    int
        The parsed duration rounded to the nearest whole second.

    Raises
    ------
    ValueError
        If the text is empty, contains unknown units, or has characters
        that cannot be parsed as part of a duration expression.
    """

    if not isinstance(text, str):
        raise TypeError("text must be a string")

    stripped = text.strip()
    if not stripped:
        raise ValueError("Duration text is empty")

    def _unit_seconds(unit_text: str) -> int:
        base = _UNIT_ALIASES.get(unit_text.lower())
        if base is None:
            raise ValueError(f"Unknown unit: {unit_text!r}")
        return _UNIT_BASE[base]

    total = 0.0
    position = 0
    matched = False

    for match in _TOKEN_RE.finditer(stripped):
        start, end = match.span()
        separator = stripped[position:start]
        if separator and separator.strip(" \t\r\n,;"):
            raise ValueError(f"Could not parse duration near: {separator!r}")

        matched = True
        position = end

        value = float(match.group("value"))
        unit = match.group("unit")
        seconds = _unit_seconds(unit)
        total += value * seconds

    remainder = stripped[position:]
    if matched:
        if remainder.strip(" \t\r\n,;"):
            raise ValueError(f"Could not parse duration near: {remainder!r}")
        return int(round(total))

    try:
        bare_value = float(stripped)
    except ValueError as exc:  # pragma: no cover - defensive
        raise ValueError("Duration expression is not valid") from exc

    seconds = _unit_seconds(default_unit)
    return int(round(bare_value * seconds))
