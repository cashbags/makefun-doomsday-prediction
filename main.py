"""Doomsday prediction entry for make.fun.

Writes one fixed line to /output/entry.txt: the world ends on Black Friday
2027, when the last TV goes on sale and humanity elbows itself out of
existence. The program takes no input, reads no clock and has no branches,
so every run produces byte-identical output.

Verified replay: /output/entry.txt sha256
46b982ac89cd2b4bb84c7301d788da8079ffc711b6e8fdd491f307ec30c391d4 (125 bytes),
identical across two local runs before this comment was added.
"""

import os

LINE = ("November 26, 2027: the world ends on Black Friday, when the last TV "
        "goes on sale and humanity elbows itself out of existence.")

GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 200


def main():
    assert GATE_MIN_CHARS <= len(LINE) <= GATE_MAX_CHARS
    assert LINE == LINE.strip()
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
