#!/usr/bin/env python3
"""Velvet Café Simmer Pot — a kitchen-only room scent recipe.

The recipe is kept as structured data (measured ingredients, ordered
steps, and a scent note) and rendered into the plain-text entry the
bounty asks for. Everything here is an ordinary kitchen ingredient;
the pot is for scenting a room, nothing else.
"""

TITLE = "Velvet Café Simmer Pot"

# (exact amount, ingredient) pairs, in the order they go into the pan.
INGREDIENTS = [
    ("500 ml", "water"),
    ("2 tbsp", "whole coffee beans, lightly cracked"),
    ("1/2", "vanilla pod, split and scraped"),
    ("1 tbsp", "brown sugar"),
    ("1", "cinnamon stick"),
    ("2 strips", "orange peel"),
    ("1/2 tsp", "cocoa powder"),
]

STEPS = [
    "Add everything to a small saucepan and bring just to a simmer.",
    "Drop to the lowest heat for 15 minutes, never a rolling boil.",
    "Set the pan where air moves, top up with hot water as it falls, "
    "and refresh after 2 hours. Room scent only.",
]

SCENT = (
    "warm espresso folded into vanilla cream, caramelised sugar "
    "underneath, with a bright orange-cocoa edge — a quiet luxury "
    "hotel lobby, not a coffee spill."
)

MAX_CHARS = 800
REQUIRED_SECTIONS = ("Ingredients:", "Steps:", "Scent:")
FORBIDDEN_WORDS = ("skin", "solvent", "alcohol")


def render_recipe():
    """Assemble the entry text from the structured recipe data."""
    ingredient_line = "; ".join(
        f"{amount} {name}" for amount, name in INGREDIENTS
    )
    numbered_steps = " ".join(
        f"{number}) {step}" for number, step in enumerate(STEPS, start=1)
    )
    blocks = [
        TITLE,
        f"Ingredients: {ingredient_line}.",
        f"Steps: {numbered_steps}",
        f"Scent: {SCENT}",
    ]
    return "\n\n".join(blocks)


def validate_entry(text):
    """Check the bounty gate before anything is written out."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(text)}"
        )
    for section in REQUIRED_SECTIONS:
        if section not in text:
            raise ValueError(f"entry is missing the {section!r} section")
    lowered = text.lower()
    for word in FORBIDDEN_WORDS:
        if word in lowered:
            raise ValueError(f"entry must not mention {word!r}")
    return text


def output_directory():
    """Resolve where entry.txt goes, most specific setting first."""
    import os
    from pathlib import Path

    for variable in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(variable)
        if value:
            return Path(value)
    return Path("/output")


def main():
    entry = validate_entry(render_recipe())
    destination = output_directory()
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / "entry.txt"
    target.write_text(entry + "\n", encoding="utf-8")
    print(f"wrote {target} ({len(entry)} characters)")


if __name__ == "__main__":
    main()
