#!/usr/bin/env python3
"""Write the Black Opium-inspired kitchen-perfumery recipe to entry.txt.

The output directory is $MAKEFUN_OUTPUT_DIR when set, else /output.
Standard library only.
"""

import os
import tempfile

# Inspired only by Black Opium's publicly known notes (black coffee,
# vanilla, jasmine, orange blossom, pear, pink pepper, patchouli, cedar);
# this is an original beginner blend, not the proprietary formula.
# The eight aroma materials sum to 3.0g in 27.0g alcohol: a 30g batch
# at 10% fragrance concentration, weighable on a 0.1g kitchen scale.
TEXT = (
    "Black Opium-inspired kitchen perfume (public notes only, not the "
    "original formula). Makes about 30g, a 10% eau de parfum. Weigh on a "
    "0.1g scale into a clean amber glass bottle: pear accord 0.4g, pink "
    "pepper oil 0.1g, coffee absolute 0.6g, jasmine sambac absolute 0.4g, "
    "orange blossom absolute 0.3g, vanilla absolute 0.7g, patchouli oil "
    "0.2g, cedarwood oil 0.3g (3.0g total), plus 27.0g perfumer's alcohol "
    "(96%). Add the alcohol first, then vanilla, coffee, patchouli and "
    "cedar; swirl until dissolved. Add jasmine and orange blossom, then "
    "pear and pink pepper last; cap and shake gently for 10 seconds. "
    "Macerate 14 days in a cool, dark cupboard, shaking once daily for the "
    "first week, then rest 3 days; paper-filter only if cloudy. Patch "
    "test: dab one drop inside the elbow, wait 24 hours, and do not use it "
    "if the skin itches, burns or reddens. Keep away from eyes, broken "
    "skin, flames and children; if sprayed skin reacts in sunlight, wash "
    "it off and stop using it."
)

MAX_CHARS = 1000


def validate(text: str) -> None:
    """Gate mirror plus content checks: notes, grams, maceration, safety."""
    if not text.strip():
        raise ValueError("recipe must not be blank")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"recipe must be 1-{MAX_CHARS} characters")
    for needle in (
        "coffee absolute 0.6g",
        "vanilla absolute 0.7g",
        "27.0g perfumer's alcohol",
        "Macerate 14 days",
        "Patch test",
    ):
        if needle not in text:
            raise ValueError(f"recipe is missing {needle!r}")


def main() -> None:
    validate(TEXT)
    output_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip() or "/output"
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    fd, tmp_path = tempfile.mkstemp(dir=output_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as tmp:
            tmp.write(TEXT + "\n")
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, target)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
