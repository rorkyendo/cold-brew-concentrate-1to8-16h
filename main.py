#!/usr/bin/env python3
"""Cold brew concentrate recipe entry for make.fun.

Writes one recipe (<=180 chars) to /output/entry.txt, falling back to
./entry.txt, or to a path given as argv[1].
"""
import os
import sys

COFFEE_G = 90
WATER_G = 720

RECIPE = (
    "90g medium-roast coffee, coarse breadcrumb grind + 720g 20°C water (1:8). "
    "Stir 10s, cover jar, steep 16h. Paper-filter; never squeeze bitter fines. "
    "Dilute 1:1 with water over ice."
)

assert COFFEE_G * 8 == WATER_G, "ratio must stay 1:8"
assert 1 <= len(RECIPE) <= 180, f"recipe is {len(RECIPE)} chars, gate is 1-180"
assert RECIPE.strip(), "recipe must not be blank"


def output_path() -> str:
    if len(sys.argv) > 1:
        return sys.argv[1]
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    return "./entry.txt"


def main() -> None:
    path = output_path()
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
