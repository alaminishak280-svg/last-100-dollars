"""Last $100 entry for the make.fun one-liner bounty.

Writes a single line to /output/entry.txt saying exactly what the
entrant would spend their last $100 on and why. Deterministic:
the same fixed line is written on every run.

The line splits the $100 into exact amounts that add up:
$47 (bike) + $31 (lock) + $22 (helmet) = $100. It names the concrete
buy, the reason (shift ends at 11, last bus leaves at 9) and ends on
the visible image of walking home in the dark.
"""

import os

# The entry line: one line, 179 characters, 181 bytes (gate: 1-280 chars).
LINE = (
    "$47 for the rusted bike outside the pawnshop, $31 for the lock, "
    "$22 for the helmet \u2014 because my shift ends at 11, the last bus "
    "leaves at 9, and I am done walking home in the dark."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
