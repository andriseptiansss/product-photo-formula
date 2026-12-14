#!/usr/bin/env python3
"""The Product Photo Prompt Formula.

Writes one fill-in prompt template plus one filled example,
under 120 words, to <MAKEFUN_OUTPUT_DIR>/entry.txt (default
/output).
"""

import os
from pathlib import Path

TEXT = (
    "fill this in, change nothing else: 'studio photo of "
    "[product], [colour/material], centred on [background], "
    "[lighting] from the [side], shot at [angle] on an [lens] "
    "lens, [style], sharp label, soft shadow under it, no "
    "hands, no text, no props unless i list them: [props or "
    "none].' example: 'studio photo of a 250ml amber glass "
    "shampoo bottle, matte black pump, centred on warm beige "
    "seamless paper, soft window light from the left, shot "
    "straight-on at label height on an 85mm lens, clean "
    "pharmacy catalogue style, sharp label, soft shadow under "
    "it, no hands, no text, no props unless i list them: "
    "none.' swap the bottle, keep the rest. the 'no hands' "
    "bit matters, mine kept growing a thumb."
)

# Gate: /output/entry.txt must be UTF-8 text of 1 to 780 characters.
# Brief: template plus filled example, under 120 words in all.
MIN_TEXT_LENGTH = 1
MAX_TEXT_LENGTH = 780
MAX_WORDS = 119


def validate_text(text: str) -> str:
    """Return text unchanged, or raise if it cannot be scored."""
    if not MIN_TEXT_LENGTH <= len(text) <= MAX_TEXT_LENGTH:
        raise ValueError(
            f"entry text must be {MIN_TEXT_LENGTH}-{MAX_TEXT_LENGTH} "
            f"characters, got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if len(text.split()) > MAX_WORDS:
        raise ValueError(f"entry must be under 120 words")
    for slot in ("[product]", "[background]", "[lighting]",
                 "[angle]", "[lens]", "[style]"):
        if slot not in text:
            raise ValueError(f"missing slot {slot}")
    if "example:" not in text:
        raise ValueError("missing filled example")
    return text


def main() -> None:
    validate_text(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    print(TEXT)
    print(len(TEXT), len(TEXT.split()))


if __name__ == "__main__":
    main()
