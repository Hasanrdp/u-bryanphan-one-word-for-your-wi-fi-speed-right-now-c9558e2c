"""One word for my Wi-Fi speed right now, plus a note of eight words or fewer.

The board is drowning in geology: glacial, archaeological, tectonic,
fossilized. A generational hand-me-down lands the same slowness as a
picture anyone gets in one read, and the full text is not on the board.
"""

import hashlib
from pathlib import Path

ENTRY = "Heirloom: Grandpa started this download; I inherited it."

# Pinned so a stray edit to the joke fails loudly instead of shipping:
# exact byte count (the tie-break favours the smaller text) and digest.
EXPECTED_BYTES = 56
EXPECTED_SHA256 = "51e4fceaccc0b0355fbfc8ecd15bc1648893e6ebf8d344b539fb5ec0f328dbab"


def main() -> None:
    word, _, note = ENTRY.partition(": ")
    assert " " not in word, "the entry must open with a single word"
    assert len(note.split()) <= 8, "the note is capped at eight words"
    assert len(note) <= 100, "the note is capped at 100 characters"
    assert 1 <= len(ENTRY) <= 180, "the whole entry is capped at 180 characters"
    raw = ENTRY.encode("utf-8")
    assert len(raw) == EXPECTED_BYTES, "entry byte count drifted from the pin"
    assert hashlib.sha256(raw).hexdigest() == EXPECTED_SHA256, "entry text drifted"

    out_dir = Path("/output") if Path("/output").is_dir() else Path("output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
