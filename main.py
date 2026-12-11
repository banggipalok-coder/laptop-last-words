#!/usr/bin/env python3
"""Validate and publish the one-line entry for laptop-last-words."""

from pathlib import Path


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.txt"
    assert source.is_file(), f"missing entry file: {source}"
    raw = source.read_text(encoding="utf-8")

    lines = [line.strip() for line in raw.splitlines() if line.strip()]
    assert len(lines) == 1, f"entry.txt must contain exactly one non-empty line, found {len(lines)}"

    line = lines[0]
    assert 1 <= len(line) <= 120, f"entry must be 1-120 characters, got {len(line)}"

    # Prefer the platform output directory; fall back to a local one
    # when /output is not writable (e.g. running on a dev machine).
    candidates = [Path("/output/entry.txt"), Path("output/entry.txt")]
    written = None
    for destination in candidates:
        try:
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_text(line + "\n", encoding="utf-8")
            written = destination
            break
        except OSError:
            continue
    assert written is not None, "could not write entry.txt to /output or output/"

    print(line)
    print(f"{len(line)} characters ({120 - len(line)} to spare) -> {written}")


if __name__ == "__main__":
    main()
