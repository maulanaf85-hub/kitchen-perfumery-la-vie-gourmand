#!/usr/bin/env python3
"""Write an original La Vie Est Belle-inspired DIY perfume recipe.

The recipe is built only from the fragrance's public notes and is sized
so every amount can be weighed on a 0.1 g kitchen scale.
"""

import os

ENTRY = """La Vie Est Belle-inspired sweet gourmand perfume (original, 50.00 g)
Oils/accords — Top: blackcurrant 0.60 g, pear 0.80 g.
Heart: iris 1.00 g, jasmine 0.90 g, orange blossom 0.70 g.
Base: praline 2.40 g, vanilla 1.80 g, patchouli 0.40 g, tonka bean 1.40 g.
Perfumer's alcohol 40.00 g. Oils total 10.00 g; finished 50.00 g (20%).
1. Tare a clean glass bottle on a 0.1 g scale. Pipette in base oils first, then heart, then top, taring between additions; swirl 30 seconds after each layer.
2. Add the alcohol slowly, cap tightly, shake gently 1 minute and label with the date.
3. Macerate 14 days in a dark cupboard, shaking daily. Rest 48 hours and test on paper; if sharp, wait 7 more days.
Patch test: dab a little on your inner elbow, wait 24 hours, and do not wear it if it itches or reddens."""


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
