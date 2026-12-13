"""One Line to Your Boss You'd Never Send.

Revision: "I present from your calendar" was a vague punch. Replaced it
with the concrete, true-to-life threat: the update goes in the meeting
title, the one place the boss actually reads. Dual-write fallback.
"""

import os

ENTRY = (
    "You moved our 1:1 four times, then called my update a surprise — it "
    "sat in the doc you renamed twice and never opened. Next time, the "
    "update goes in the meeting title."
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
