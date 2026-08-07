# Created by GitHub Copilot
"""Fibonacci sequence generator CLI."""

import argparse
import sys


def fibonacci(n: int) -> list[int]:
    """Return the first n numbers of the Fibonacci sequence.

    Args:
        n: The number of terms to generate. Must be a positive integer.

    Returns:
        A list containing the first n Fibonacci numbers.
    """
    if n <= 0:
        return []
    if n == 1:
        return [0]

    sequence = [0, 1]
    while len(sequence) < n:
        sequence.append(sequence[-1] + sequence[-2])
    return sequence


def build_parser() -> argparse.ArgumentParser:
    """Create argument parser for the Fibonacci CLI."""
    parser = argparse.ArgumentParser(description="Output the Fibonacci sequence")
    parser.add_argument(
        "count",
        type=int,
        help="Number of terms to output",
    )
    return parser


def main(args: list[str] | None = None) -> int:
    """CLI entry point.

    Args:
        args: Command-line arguments (defaults to sys.argv[1:]).

    Returns:
        Exit code (0 for success, non-zero for failure).
    """
    parser = build_parser()
    parsed = parser.parse_args(args)

    if parsed.count <= 0:
        parser.error("count must be a positive integer")

    result = fibonacci(parsed.count)
    print(", ".join(str(x) for x in result))
    return 0


if __name__ == "__main__":
    sys.exit(main())
