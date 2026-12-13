"""Your Fridge Light Saw Everything at 3 A.M.

Revision: the first draft sat at 159/160 chars, too close to the gate.
Trimmed "spoon in hand" to "spoon raised" and swapped a full stop for a
semicolon so the final witness punch lands cleaner. Dual-write fallback.
"""

import os

ENTRY = (
    "Third night on your sister's tiramisu: 'just leveling it,' you mumble, "
    "spoon raised. Blame the dog at breakfast; I stay lit so the flat "
    "corner has a witness."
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
