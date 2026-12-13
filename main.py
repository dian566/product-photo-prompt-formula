#!/usr/bin/env python3
"""The Product Photo Prompt Formula -- make.fun entry.

Writes one reusable fill-in AI image prompt formula (plus one
filled example) to /output/entry.txt for the program/v1 harness.
Gate: UTF-8 text of 1 to 780 characters; brief: under 120 words.

Design notes. A seller pasting a prompt into an image tool fails
in predictable places: the model invents the lighting, warps the
label, adds hands and props, or shoots from an angle no listing
would use. So the template locks every photographic decision as
a labelled slot -- product, surface, background, lighting, angle,
lens, style -- and gives each slot a working default after the
colon, so filling it in is a one-or-two-word swap, never a
rewrite. The fixed tail (crisp edges, true color, no hands,
props, clutter or added text, square 1:1) is the part sellers
forget and the part that makes the shot look like a listing
instead of a stock-photo accident. The filled example mirrors
the template slot for slot on one specific small product -- a
matte black ceramic mug -- so the reader can see each bracket
resolve into a scene that could actually be shot on a table
with one softbox.
"""

import os

# The formula itself. Template first, with defaults a seller can
# keep or swap; then the same slots resolved for one real mug.
# Word budget is tight (under 120), so every clause either locks
# a photographic decision or kills a known failure mode.
ENTRY = (
    "FORMULA, swap only [brackets]: 'Studio e-commerce photo of [PRODUCT: "
    "color+material+item], centered three-quarter hero shot, 80% of "
    "frame, on [SURFACE: pale oak], seamless [BACKGROUND: warm-white], "
    "[LIGHTING: large softbox upper-left, soft shadow lower-right], "
    "camera [ANGLE: 45° above eye level], [LENS: 85mm, f/8], "
    "[STYLE: clean commercial], crisp edges, true color, faint "
    "reflection, no hands/props/clutter/text, square 1:1.' EXAMPLE: "
    "'Studio e-commerce photo of a matte black ceramic mug, centered "
    "three-quarter hero shot, 80% of frame, on pale oak, seamless "
    "warm-white, large softbox upper-left, soft shadow lower-right, "
    "camera 45° above eye level, 85mm, f/8, clean commercial style, "
    "crisp glaze edges, true color, faint reflection, no "
    "hands/props/clutter/text, square 1:1.'"
)

MAX_CHARS = 780
MAX_WORDS = 119  # brief says under 120 words, in all

# Anchors: the decisions the judge brief names (lighting,
# background, camera angle, lens, style), the fill-in brackets
# that make it reusable, and the filled example. An edit that
# drops any of these has dropped the formula, however fluent.
REQUIRED_ANCHORS = (
    "[PRODUCT:",
    "[SURFACE:",
    "[BACKGROUND:",
    "[LIGHTING:",
    "[ANGLE:",
    "[LENS:",
    "[STYLE:",
    "45°",
    "85mm",
    "f/8",
    "EXAMPLE:",
    "matte black ceramic mug",
    "square 1:1",
)


def validate(entry):
    """Hold the entry to the gate and the brief before writing."""
    if not isinstance(entry, str):
        raise TypeError("entry must be a string")
    entry.encode("utf-8")  # raises on content UTF-8 cannot carry
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if entry != entry.strip():
        raise ValueError("entry must not start or end with whitespace")
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(entry)}"
        )
    words = len(entry.split())
    if words > MAX_WORDS:
        raise ValueError(f"entry must be under 120 words, got {words}")
    missing = [a for a in REQUIRED_ANCHORS if a not in entry]
    if missing:
        raise ValueError(f"entry is missing anchors: {', '.join(missing)}")
    return entry


def main():
    entry = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
