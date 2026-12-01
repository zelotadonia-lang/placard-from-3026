"""Placard from 3026: explain a 2026 household object to future archaeologists.

Writes the tournament-winning museum wall card to /output/entry.txt.
Gate: 1-280 UTF-8 chars, one sentence, no trailing newline (193 chars here).
Winner of a 14-candidate blind-judged tournament; calibration beat the
"Raccoon with a Mortgage" anchor 6-0.
"""
import os

LINE = "Toaster, 2026: a slotted metal box that browned bread on a dial numbered one to six, a scale no household ever agreed on, and which produced, at setting three, one side pale and one side burnt."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
