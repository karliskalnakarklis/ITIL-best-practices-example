"""Command line entry point for versiondemo.

A deliberately small program: it converts a Celsius temperature to Fahrenheit
and can report its own version. The point of this project is the release and
maintenance workflow around the code, not the code itself.
"""

import argparse

from versiondemo import __version__


def celsius_to_fahrenheit(celsius: float) -> float:
    """Convert a Celsius temperature to Fahrenheit."""
    return celsius * 9 / 5 + 32


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="versiondemo",
        description="Convert a Celsius temperature to Fahrenheit.",
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"versiondemo {__version__}",
    )
    parser.add_argument(
        "celsius",
        type=float,
        help="Temperature in degrees Celsius",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    fahrenheit = celsius_to_fahrenheit(args.celsius)
    print(f"{args.celsius} C = {fahrenheit} F")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
