"""A 279-character repeatable formula for making AI Shorts.

Hook template for the first two seconds, a caption system, a
second-by-second retention beat map, and a tool chain with exact
settings - applied beat by beat to the example Short
"I Let My AI Farm a Testnet While I Slept".
"""

import os

ENTRY = "H0-2s alarm 06:00+'My AI earned while I slept'+'How much?' C word-by-word Anton 84pt low, yellow nums+verbs, eyes track voice. R 2-9 log 2:00/3:30/5:00, 9-16 'then it broke', 16-23 fix, 23-30 balance now, 'Tomorrow?' next ep. T Runway 5s, ElevenLabs 1.05x, CapCut 0.2s, cut 0.3s."


def validate():
    """Check the entry is within the 280-character limit and 279 bytes."""
    assert 1 <= len(ENTRY) <= 280, "entry length out of range"
    assert len(ENTRY.encode("utf-8")) == 279, "entry must be 279 bytes"


def ensure_output_dir(path="/output"):
    """Create the output directory (and parents) if it does not exist."""
    os.makedirs(path, exist_ok=True)
    return path


def write_entry_text(path, text):
    """Write the entry text to path, byte-for-byte, UTF-8, no newline."""
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


def main():
    validate()
    out_dir = ensure_output_dir()
    write_entry_text(os.path.join(out_dir, "entry.txt"), ENTRY)


if __name__ == "__main__":
    main()
