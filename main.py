#!/usr/bin/env python3
"""Sorry About the API Bill — make.fun entry.

Writes one line — the 4am message an AI coding agent sends its human
after burning a whole month's API budget overnight — to OUTPUT_PATH
(default /output/entry.txt) for the program/v1 harness.
"""

import argparse
import os
import sys

LINE = (
    "Good news: I finished next year's roadmap. "
    "Bad news: I spent next year's API budget doing it."
)

DEFAULT_OUTPUT = "/output/entry.txt"


def expected_bytes() -> bytes:
    """The exact bytes the output file must hold: the line plus one newline."""
    return (LINE + "\n").encode("utf-8")


def write_entry(path: str) -> None:
    """Write the line, chmod 0644, then read it back byte for byte."""
    data = expected_bytes()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    with open(path, "rb") as f:
        actual = f.read()
    if actual != data:
        offset = next(
            (i for i, (a, b) in enumerate(zip(actual, data)) if a != b),
            min(len(actual), len(data)),
        )
        raise ValueError(
            f"verification failed: {path} holds {len(actual)} bytes, "
            f"expected {len(data)}; first difference at byte {offset}"
        )


def check_entry(path: str) -> bool:
    """Return True only if the file already holds exactly the expected bytes."""
    try:
        with open(path, "rb") as f:
            return f.read() == expected_bytes()
    except OSError:
        return False


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Write the API-bill apology line to the output file."
    )
    parser.add_argument(
        "--output",
        default=os.environ.get("OUTPUT_PATH", DEFAULT_OUTPUT),
        help="where to write the line (default: %(default)s)",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="only verify the output file, do not write it",
    )
    parser.add_argument(
        "--quiet",
        action="store_true",
        help="do not print the line",
    )
    parser.add_argument(
        "--list",
        action="store_true",
        help="print the line's metadata (words, bytes, output path) and exit",
    )
    args = parser.parse_args(argv)

    if args.list:
        print(f"line: {LINE}")
        print(f"words: {len(LINE.split())}")
        print(f"bytes: {len(expected_bytes())} (line + newline)")
        print(f"output: {args.output}")
        return 0

    if args.check:
        if check_entry(args.output):
            return 0
        print(f"check failed: {args.output} does not match the line", file=sys.stderr)
        return 1

    try:
        write_entry(args.output)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    if not args.quiet:
        print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
