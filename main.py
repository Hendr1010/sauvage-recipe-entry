#!/usr/bin/env python3
"""Sauvage at Home: One DIY Recipe - make.fun entry.

Writes one short inspired-by DIY perfume recipe to /output/entry.txt:
a 20 ml, 15% EDP built from the public Dior Sauvage notes - Calabrian
bergamot on top, Sichuan pepper, lavender and star anise in the heart,
ambroxan and vanilla at the base - with measurable proportions, mixing
order, maceration, dilution and home-blending safety notes.
"""

import os

ENTRY = (
    "Sauvage at Home \u2014 20 ml, 15% EDP (inspired-by, not the commercial formula)\n"
    "\n"
    "Bergamot opens bright and fresh, peppered lavender follows, and ambroxan with vanilla dries down warm and woody.\n"
    "\n"
    "Concentrate (60 drops = 3.0 ml): base first \u2014 ambroxan 10% solution 13 drops, vanilla absolute 10% 10 drops; heart \u2014 lavender oil 12 drops, Sichuan pepper oil 6 drops, star anise oil 5 drops; top last \u2014 Calabrian bergamot oil (bergapten-free) 14 drops. Stir 1 min in a glass beaker.\n"
    "\n"
    "Macerate the concentrate 48 hours, sealed, cool and dark. Add 17.0 ml perfumer's alcohol (96% ethanol), stir, then rest 14 days, shaking daily the first week. Chill 24 hours, filter if cloudy. Makes 20 ml at 15%.\n"
    "\n"
    "Safety: patch-test the diluted blend on your inner forearm and wait 24 hours; keep alcohol away from flame and sparks, mix in a ventilated room, never spray on broken skin, avoid sun on sprayed skin for 12 hours, store sealed, cool, dark, out of children's reach."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 1000

# Drops named in the recipe, in mixing order (base, heart, top).
# They must add to 60 drops = 3.0 ml of concentrate, so that
# 3.0 ml + 17.0 ml alcohol = 20 ml at exactly 15%.
RECIPE_DROPS = (13, 10, 12, 6, 5, 14)
CONCENTRATE_ML = 3.0
ALCOHOL_ML = 17.0
FINAL_CONCENTRATION = 0.15


def verify_formula() -> None:
    """Check the recipe arithmetic before writing anything."""
    if sum(RECIPE_DROPS) != 60:
        raise ValueError("recipe drops do not add to 60")
    total_ml = CONCENTRATE_ML + ALCOHOL_ML
    if abs(CONCENTRATE_ML / total_ml - FINAL_CONCENTRATION) > 1e-9:
        raise ValueError("final concentration is not 15%")
    for label in ("ambroxan", "vanilla", "lavender", "Sichuan pepper",
                  "star anise", "bergamot", "patch-test", "48 hours",
                  "14 days", "17.0 ml", "15%"):
        if label not in ENTRY:
            raise ValueError(f"entry is missing: {label}")


def validate(text: str) -> None:
    """Mirror the house gate: UTF-8 text, 1-1000 chars, not only whitespace."""
    if not text.strip():
        raise ValueError("entry is blank")
    if len(text) > MAX_CHARS:
        raise ValueError("entry exceeds 1000 characters")
    text.encode("utf-8")


def write_entry() -> str:
    verify_formula()
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        raise ValueError("read-back does not match the entry")
    return written


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
