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
    "original formula). Makes 30g, 10% eau de parfum. Put 27.0g "
    "perfumer's alcohol (96%) in an amber bottle on a 0.1g scale; "
    "re-tare for each addition. Warm thick absolutes in hands to drop "
    "cleanly, then weigh "
    "in vanilla absolute 0.8g, coffee absolute 0.6g, "
    "patchouli oil 0.2g and cedarwood oil 0.3g, swirling until dissolved. "
    "Add jasmine sambac absolute 0.3g and orange blossom absolute 0.4g, "
    "then pear accord 0.3g and pink pepper oil 0.1g last (3.0g "
    "undiluted total); cap and shake 10 seconds. Macerate 14 days "
    "cool/dark, shaking daily in week 1, then rest 3 days; decant off "
    "any sediment. Blotter-test after 1 hour; if coffee is harsh, add "
    "vanilla "
    "0.1g plus alcohol 0.9g and macerate 3 more days. Label, store "
    "cool/dark, use within a year. Patch "
    "test one drop inside the elbow for 24 hours; do not use it if it "
    "itches, burns or reddens. Keep from eyes, broken skin, flames and "
    "children; wash off and stop if skin reacts."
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
        "vanilla absolute 0.8g",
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
