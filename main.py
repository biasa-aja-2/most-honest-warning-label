"""Write the most honest warning label for humans to entry.txt.

Pure standard library. Deterministic: no time, randomness, network or
external input. Reads MAKEFUN_OUTPUT_DIR and writes one single line.
"""

import os

ENTRY = (
    "WARNING: Runs on coffee and spite, cries at dog videos, "
    "forgets why it entered the room, and still insists it is fine."
)


def validate(entry):
    """Enforce the sealed scorer's gate: UTF-8, 1-180 chars, <=25 words,
    exactly one line, not blank."""
    text = entry.encode("utf-8").decode("utf-8")
    assert 1 <= len(text) <= 180, "entry must be 1-180 characters"
    assert text.strip(), "entry must not be blank"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert len(text.split()) <= 25, "entry must be at most 25 words"
    return text


def main():
    output_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(validate(ENTRY))


if __name__ == "__main__":
    main()
