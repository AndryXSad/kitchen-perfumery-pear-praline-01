"""Write one short DIY perfume recipe inspired by La Vie Est Belle's public notes.

Design: a 30.0 g beginner batch. Nine scent oils mirror the public pyramid
(pear and blackcurrant on top; iris, jasmine and orange blossom in the heart;
praline, vanilla, patchouli and tonka bean at the base) at 0.1 g weighable
amounts totalling 4.5 g, diluted in 25.5 g perfumer's alcohol for a 15%
blend. Ordered mixing and 14-day maceration steps follow, and the text closes
with a single patch-test safety note. The whole entry stays under the
800-character gate.
"""

import os
from pathlib import Path

# Ingredient groups in pyramid order: (note, grams). Amounts are multiples of
# 0.1 g so a kitchen scale can weigh each one.
TOP = [("pear", 0.6), ("blackcurrant", 0.4)]
HEART = [("iris", 0.7), ("jasmine", 0.6), ("orange blossom", 0.5)]
BASE = [("praline", 0.7), ("vanilla", 0.5), ("patchouli", 0.3), ("tonka bean", 0.2)]
ALCOHOL_G = 25.5


def format_group(label, items):
    parts = ", ".join(f"{name} {grams:.1f} g" for name, grams in items)
    return f"{label}: {parts}."


def build_recipe():
    oils_g = sum(grams for group in (TOP, HEART, BASE) for _, grams in group)
    total_g = oils_g + ALCOHOL_G
    lines = [
        "Pear-Praline Kitchen Perfume (inspired by La Vie Est Belle; original blend)",
        f"Makes {total_g:.1f} g; weigh oils on a 0.1 g scale:",
        format_group("Top", TOP),
        format_group("Heart", HEART),
        format_group("Base", BASE),
        f"Perfumer's alcohol {ALCOHOL_G:.1f} g. Total {total_g:.1f} g (15% oils).",
        "1. In a clean glass bottle add base, then heart, then top oils; swirl 30 seconds.",
        "2. Pour in alcohol slowly, cap, shake gently 1 minute until clear.",
        "3. Macerate 14 days in a dark cupboard, shaking 10 seconds daily, until the "
        "bright top settles into the floral heart and warm sweet base.",
        "4. Rest 2 days, funnel into a spray bottle, label with date and ingredients.",
        "Patch test: spray once on inner elbow, wait 24 hours, and do not use if "
        "irritation appears.",
    ]
    return "\n".join(lines)


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(build_recipe(), encoding="utf-8")


if __name__ == "__main__":
    main()
