"""Vanilla-coffee room scent: a simmer-pot recipe, room use only."""

import os
from pathlib import Path

ENTRY = """Vanilla-Coffee Room Scent (simmer pot, room scent only)

Ingredients: 750 ml water, 3 tbsp coarsely ground coffee, 1 split vanilla pod (or 2 tsp vanilla extract), 1 cinnamon stick, 2 wide strips of orange peel, 1 tsp cocoa powder, pinch of salt.

1. Add everything to a small saucepan; bring just to a boil.
2. Drop to the lowest simmer, lid ajar, 20-30 minutes; top up water as needed, never leave unattended.
3. Strain into a heatproof bowl and set it where air moves; re-simmer the liquid once the next day.

Scent: warm espresso folded into vanilla cream, with cinnamon and orange lifting it like a hotel lobby in winter."""
OUTPUT_PATH = Path("/output/entry.txt")


def write_entry() -> str:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")
    return ENTRY


if __name__ == "__main__":
    print(write_entry())
