"""Funniest One-Line Review of Being Human Wins.

Final revision: /output/entry.txt is the primary target; the current
directory copy is written best-effort so local runs can be verified.
Wording: "leaks from the eyes at sad songs" for a more specific image.
"""

import os

ENTRY = (
    "Great graphics, terrible battery: needs charging nightly, leaks from "
    "the eyes at sad songs, and its knees now forecast rain — three stars."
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
