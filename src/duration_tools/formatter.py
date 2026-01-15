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


def parse_duration(text: str, *, default_unit: str = "seconds") -> int:
    """Parse a human-readable duration string into a number of seconds.

    This function is intentionally left unimplemented in the baseline
    project. It is the primary new feature for the challenge and should
    be implemented by the participant.

    Parameters
    ----------
    text:
        Human-entered duration expression, e.g. "1h 30m" or "2.5 hours".
    default_unit:
        Unit to assume when the string contains a bare number with no
        explicit unit. Expected values might include "seconds",
        "minutes", or "hours".

    Returns
    -------
    int
        The parsed duration in whole seconds.

    Raises
    ------
    ValueError
        If the text cannot be parsed according to the rules you design.
    """

    raise NotImplementedError(
        "parse_duration is not implemented in the baseline project. "
        "Implement it as part of the new feature."
    )
