# Kitchen Perfumery — La Vie Est Belle-Inspired Recipe

[![make.fun competition](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)
[![make.fun rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/maulanaf85-hub/kitchen-perfumery-la-vie-gourmand/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)
[![make.fun reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/maulanaf85-hub/kitchen-perfumery-la-vie-gourmand/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)

An original DIY perfume recipe inspired by La Vie Est Belle, built only
from its public notes. `main.py` writes the recipe to `/output/entry.txt`.

## Design

- All nine public notes are used in their published layers: blackcurrant
  and pear on top; iris, jasmine and orange blossom in the heart; praline,
  vanilla, patchouli and tonka bean in the base.
- The fragrance oils total exactly 10.00 g and the finished perfume
  50.00 g (20% in perfumer's alcohol), so every amount is a clean multiple
  of 0.10 g that a beginner can weigh on a 0.1 g kitchen scale.
- The base carries 60% of the oils for the sweet gourmand character, with
  patchouli kept small (0.40 g) so it grounds the blend without taking over.
- Numbered mixing and 14-day maceration steps assume no prior blending
  experience, and the recipe closes with a single patch-test note.
- It is an original inspired-by blend, not the proprietary formula.

## Run

```sh
python3 -P -s main.py
```

This writes the recipe (794 characters, within the 800-character gate) as
UTF-8 text to `/output/entry.txt`. Set `OUTPUT_DIR` to write elsewhere for
local testing.
