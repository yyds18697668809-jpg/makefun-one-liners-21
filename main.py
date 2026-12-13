"""Your Game Character's One-Line Yelp Review of How You Play.

Revision: added "twice" — dying once to the tutorial fence is an accident,
dying twice is a character review. Dual-write fallback for local runs.
"""

import os

ENTRY = (
    "One star. He saved 41 healing potions for a boss he never reached, "
    "then died twice to the tutorial fence. I respawn; he apologizes to "
    "the controller. Would not be played again."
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
