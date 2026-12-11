"""Emit the dying laptop's last words (max 120 characters)."""

from pathlib import Path

MAX_CHARS = 120


def main() -> None:
    root = Path(__file__).resolve().parent
    raw = (root / "entry.txt").read_text(encoding="utf-8")
    lines = raw.rstrip("\r\n").splitlines()
    assert len(lines) == 1 and lines[0].strip(), "entry must be exactly one non-empty line"
    line = lines[0].strip()
    assert 1 <= len(line) <= MAX_CHARS, f"entry is {len(line)} chars, max {MAX_CHARS}"

    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(line + "\n", encoding="utf-8")
    except OSError:
        local = root / "output" / "entry.txt"
        local.parent.mkdir(parents=True, exist_ok=True)
        local.write_text(line + "\n", encoding="utf-8")

    print(f"{line} ({len(line)} chars)")


if __name__ == "__main__":
    main()
