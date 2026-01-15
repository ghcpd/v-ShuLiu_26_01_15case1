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
        help=(
            "duration expression, e.g. '1h 30m'. In the baseline project, "
            "this subcommand is not yet implemented."
        ),
    )
    p_parse.add_argument(
        "--default-unit",
        choices=["seconds", "minutes", "hours"],
        default="seconds",
        help="unit to assume when no explicit unit is present",
    )

    return parser


def main(argv: list[str] | None = None) -> int:
    if argv is None:
        argv = sys.argv[1:]

    parser = _build_parser()
    args = parser.parse_args(argv)

    if args.command == "format":
        result = format_duration(args.seconds, style=args.style)
        print(result)
        return 0

    if args.command == "parse":
        # This is intentionally left as a stub in the baseline
        # repository. Your task is to replace this with a real
        # implementation that calls parse_duration and handles
        # errors appropriately.
        sys.stderr.write("TODO: 'parse' subcommand is not implemented yet.\n")
        return 1

    parser.error(f"Unknown command: {args.command}")
    return 2


if __name__ == "__main__":  # pragma: no cover - CLI entry point
    raise SystemExit(main())
