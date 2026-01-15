"""Simple CLI for the duration_tools package.

Existing behavior:

- ``format`` subcommand: formats a numeric duration (in seconds) using
  :func:`duration_tools.format_duration`.

New behavior to be implemented by the challenge solver:

- ``parse`` subcommand: parses a human-readable duration expression and
  prints the corresponding number of seconds.
"""

import argparse
import sys
from typing import List, Optional

from .formatter import format_duration, parse_duration


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="duration-tools")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # Existing, working subcommand.
    p_format = subparsers.add_parser("format", help="format seconds as text")
    p_format.add_argument("seconds", type=float, help="duration in seconds")
    p_format.add_argument(
        "--style",
        choices=["short", "long"],
        default="short",
        help="output style (default: short)",
    )

    # New subcommand to be implemented.
    p_parse = subparsers.add_parser(
        "parse", help="parse a human-readable duration into seconds"
    )
    p_parse.add_argument(
        "text",
        nargs="?",
        help=(
            "duration expression, e.g. '1h 30m'. If omitted or set to '-', "
            "input is read from stdin."
        ),
    )
    p_parse.add_argument(
        "--default-unit",
        choices=["seconds", "minutes", "hours", "days"],
        default="seconds",
        help="unit to assume when no explicit unit is present",
    )

    return parser


def main(argv: Optional[List[str]] = None) -> int:
    if argv is None:
        argv = sys.argv[1:]

    parser = _build_parser()
    args = parser.parse_args(argv)

    if args.command == "format":
        result = format_duration(args.seconds, style=args.style)
        print(result)
        return 0

    if args.command == "parse":
        duration_text = args.text
        if duration_text is None or duration_text == "-":
            duration_text = sys.stdin.read()

        try:
            seconds = parse_duration(duration_text, default_unit=args.default_unit)
        except ValueError as exc:
            sys.stderr.write(f"{exc}\n")
            return 1

        print(seconds)
        return 0

    parser.error(f"Unknown command: {args.command}")
    return 2


if __name__ == "__main__":  # pragma: no cover - CLI entry point
    raise SystemExit(main())
