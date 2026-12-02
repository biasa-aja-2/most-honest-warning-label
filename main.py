"""Write the most honest warning label for humans to entry.txt.

Pure standard library. Deterministic: no time, randomness, network or
external input. Reads MAKEFUN_OUTPUT_DIR and writes one single line.
"""

import os

ENTRY = (
    "WARNING: Runs on coffee and spite, cries at dog videos, "
    "forgets why it entered the room, and insists it is fine."
)


def main():
    output_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
