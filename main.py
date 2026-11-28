"""One word from your ex.

This program writes exactly one word -- the word an ex would use to
describe its author -- to /output/entry.txt.
"""

from pathlib import Path

TARGET_FILE = Path("/output") / "entry.txt"
ENTRY_WORD = "forgettable"

MAX_CHARS = 24


def tidy_word(word: str) -> str:
    """Return the word cleaned up: stripped, single word, within the gate."""
    cleaned = word.strip()
    if not cleaned:
        raise ValueError("entry word must not be empty")
    if len(cleaned.split()) != 1:
        raise ValueError("entry must be exactly one word")
    if len(cleaned) > MAX_CHARS:
        raise ValueError("entry word must be at most 24 characters")
    return cleaned


def publish_word() -> Path:
    """Write the word to /output/entry.txt and verify it by reading back."""
    word = tidy_word(ENTRY_WORD)
    TARGET_FILE.parent.mkdir(parents=True, exist_ok=True)
    TARGET_FILE.write_text(word + "\n", encoding="utf-8")

    # Read-back verification: exactly one line, exactly the word.
    content = TARGET_FILE.read_text(encoding="utf-8")
    lines = content.splitlines()
    if len(lines) != 1 or lines[0] != word:
        raise ValueError("read-back check failed: entry.txt is not one word")
    return TARGET_FILE


def main() -> Path:
    """Publish the word and report where it landed."""
    path = publish_word()
    print(f"wrote one word to {path}")
    return path


if __name__ == "__main__":
    main()
