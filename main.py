"""Your Wallet's One-Line Yelp Review of Your Spending.

Revision: "Service was fine" was generic filler. Replaced it with the
wallet's own voice — "I never once refused" — which sets up the Friday
return punch. Dual-write fallback for local verification.
"""

import os

ENTRY = (
    "Two stars: a $14 focus candle, a meditation app unopened since March, "
    "and nine years carrying his unstamped loyalty card. I never once "
    "refused. He will return Friday; he always does."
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
