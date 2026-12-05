#!/usr/bin/env python3
"""make.fun entry: The Friday Production Excuse-Off.

Writes one funny line a developer would use to explain away breaking
production on a Friday, to /output/entry.txt. Pure Python 3.13 stdlib,
no network, no input files.
"""

from pathlib import Path

ENTRY = (
    "The 4:59pm Friday deploy passed in staging; production disagreed, "
    "so I am now in a long-term relationship with the rollback button."
)

MAX_CHARS = 200


def validate(text: str) -> str:
    """Gate: UTF-8 text, 1 to 200 characters, not only whitespace."""
    if not text or not text.strip():
        raise ValueError("entry is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")
    text.encode("utf-8")
    return text


def main() -> None:
    text = validate(ENTRY)
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {out_path}")


if __name__ == "__main__":
    main()
