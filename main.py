"""Bitcoin Next Friday: One Number, One Reason.

Revision: code structure only — dual-write to /output (primary) and the
current directory (best-effort local fallback). The prediction sentence
and every number in it are intentionally unchanged.
"""

import os

ENTRY = (
    "BTC closes Friday, Dec 18 at $51,240 as shorts cover into thin holiday "
    "liquidity above the $48,218 high; dead on a close below $47,369."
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
