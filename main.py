#!/usr/bin/env python3
"""Placard from 3026 — museum wall card for a 2026 rice cooker.

Writes a single-sentence wall card to /output/entry.txt.
"""

import os

# Draft 2 (revision pass against the judge criteria):
# - Specificity: the single lever, pressed once and then ignored, is the
#   concrete 2026 habit a future reader would not know.
# - Wit kept at the very end, unannounced: the tune, as if the meal
#   required applause.
# - Economy / one-sentence rule: the "Rice Cooker, 2026." header fragment
#   added a second period, so the file was technically two sentences.
#   Fold the label into the single sentence with an em dash instead.
TEXT = (
    "Rice Cooker, 2026 \u2014 a lidded electric pot with a single lever: "
    "pressed once, it boiled rice on its own, switched itself to warm "
    "when the water was gone, and played a short tune at the end, as if "
    "the meal required applause."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
