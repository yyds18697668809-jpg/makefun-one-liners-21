"""The Coco Mademoiselle Copycat Perfume Recipe Contest.

Revision: added practical adjustment rules (too sweet / citrus fading)
so the recipe is fixable on a second batch, not just copyable once.
Drop math rechecked: base 24 + heart 20 + top 16 = 60 drops = 3 ml,
plus 12 ml alcohol = 15 ml at 20%. Dual-write fallback.
"""

import os

ENTRY = (
    "15 ml, 20%: in a dark glass bottle add base first — patchouli 8, "
    "white musk 8, vanilla 5, vetiver 3 drops; rest 10 min (the anchor). "
    "Heart: rose 10, jasmine 6, lychee fragrance oil 4. Top: sweet orange "
    "8, FCF bergamot 8. That is 60 drops = 3 ml; add 12 ml perfumer's "
    "alcohol, cap, shake gently. Rest 48 hours dark, shake once, then test "
    "on a strip: citrus first, rose-lychee heart, warm patchouli-musk "
    "drydown. Too sweet? Next batch cut vanilla to 3, add 2 patchouli. "
    "Citrus gone in an hour? Add 2 bergamot, never more orange. "
    "Patch-test skin, keep from eyes/flame/sun, do not drink."
)


def write_entry() -> list[str]:
    written = []
    for output_dir in ("/output", "."):
        path = os.path.join(output_dir, "entry.txt")
        try:
            os.makedirs(output_dir, exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(ENTRY + "\n")
            written.append(path)
        except OSError:
            continue
    if not written:
        raise OSError("could not write entry.txt anywhere")
    return written


def main() -> None:
    written = write_entry()
    print(ENTRY)
    print(f"chars={len(ENTRY)} written={','.join(written)}")


if __name__ == "__main__":
    main()
