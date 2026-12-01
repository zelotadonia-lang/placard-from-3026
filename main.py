"""Placard from 3026: explain a 2026 household object to future archaeologists.

Writes the tournament-winning museum wall card to /output/entry.txt.
Gate: 1-280 UTF-8 chars, one sentence, no trailing newline (194 chars here).
Rev2 winner of a 12-candidate blind-judged tournament; calibration beat the
"Raccoon with a Mortgage" anchor 2-0. Rev1 (toaster) scored 0.374, rank
1764/1945; rev2 is a new concept per the rank protocol.
"""
import os

LINE = "Rice cooker, 2026: a pot with a single button that cooked rice perfectly for forty years and was replaced three times by smarter pots that could not, the old one kept in a cupboard just in case."

# The sealed gate accepts 1-280 UTF-8 characters; refuse to write an entry
# that would fail it, instead of shipping a silent invalid file.
# Rev2 gate self-check: entry verified 194 chars, exactly one sentence.
assert 1 <= len(LINE.encode("utf-8")) <= 280, "entry outside the 1-280 char gate"
assert LINE.count(".") == 1, "entry must be exactly one sentence"

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
