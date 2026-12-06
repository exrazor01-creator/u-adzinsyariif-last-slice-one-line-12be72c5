"""Write the funniest single line from the last slice of pizza nobody took.

The line is spoken by the slice itself, in first person throughout:
twenty minutes of adults debating who deserves it, then the lid
closing on it. The concrete detail is the closed lid and the wait;
the punch lands in the last few words, where the abandoned slice
claims to be the bravest thing in the box. The cold angle is twisted
into a badge of honour, not just complained about.

Gate guard: the entry must be UTF-8 text of 1 to 140 characters, a
single line, and not only white space - the same gate the sealed
scorer applies to /output/entry.txt. Refuse to write anything that
fails it, so a bad line can never reach the judge.
"""

from pathlib import Path

ENTRY = (
    "They spent twenty minutes deciding who deserved me, then closed "
    "the lid. I went cold, congealed \u2014 and still the bravest thing "
    "in this box."
)

MIN_CHARS = 1
MAX_CHARS = 140


def validate(text: str) -> None:
    """Raise SystemExit unless the text passes the scorer's gate."""
    if not isinstance(text, str):
        raise SystemExit("entry is not text")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise SystemExit(
            f"entry is {len(text)} characters, must be {MIN_CHARS}-{MAX_CHARS}"
        )
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if not text.strip():
        raise SystemExit("entry must not be only white space")
    if text != text.strip():
        raise SystemExit("entry must not have leading or trailing white space")
    if any(ord(ch) < 32 for ch in text):
        raise SystemExit("entry must not contain control characters")
    text.encode("utf-8")  # raises if the text is not valid UTF-8


def main() -> None:
    validate(ENTRY)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
