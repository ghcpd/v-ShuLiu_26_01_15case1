"""Minimal duration formatting library.

Currently supports formatting durations into human-readable strings via
:func:`format_duration` and :func:`format_timedelta`.

A stub for :func:`parse_duration` exists but is not yet implemented.
This is intentional: it is the main new feature to be implemented by
participants.
"""

from .formatter import format_duration, format_timedelta, parse_duration

__all__ = ["format_duration", "format_timedelta", "parse_duration"]
