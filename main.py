"""Entry for the make.fun the song on repeat in your life competition.

Writes the one-liner to /output/entry.txt (override the directory
with MAKEFUN_OUTPUT_DIR for local testing).
"""

import os
from pathlib import Path

# Voice: a guilty-pleasure anthem treated like classified information.
ENTRY = (
    "Mr. Brightside - eleven years on repeat, and I still whisper "
    "'coming out of my cage' every time, like a confession only my "
    "headphones are cleared to hear."
)
MAX_CHARS = 200


def main() -> None:
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= MAX_CHARS, (
        f"entry is {len(ENTRY)} characters, limit is {MAX_CHARS}"
    )
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"entry.txt written: {len(ENTRY)} characters (limit {MAX_CHARS})")


if __name__ == "__main__":
    main()
