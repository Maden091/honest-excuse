"""Emit the single honest excuse this entry is built around."""

from pathlib import Path

EXCUSE = (
    "I kept polishing the easy parts because "
    "the hard part scared me a little."
)
MAX_CHARS = 280


def check(text):
    """Reject anything that is not exactly one brief line."""
    if not text or len(text) > MAX_CHARS:
        raise ValueError("excuse must fit the character budget")
    if text.strip() != text or "\n" in text:
        raise ValueError("excuse must be one clean line")
    if "sorry" in text.lower():
        raise ValueError("honest, not apologetic")
    return text


def main():
    target = Path("/output")
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(check(EXCUSE) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
