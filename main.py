"""Five Seconds to Explain the Glass (variant 2).

Writes the single sentence a house cat would say in the five seconds
after sweeping a glass off the table, to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set).

Pure Python 3.13 standard library, deterministic, no network.
"""

import os

# The cat's statement: a territorial eviction, not an accident report.
# The glass kept reflecting a second cat, so the cat removed the
# intruder. Flat, certain, self-interested voice; the joke turns on
# the last word. No apology, no confession, one sentence.
ENTRY = (
    "Every time I walked past that glass, another cat stared back "
    "at me from inside it, so I evicted the intruder."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError("entry must be 1 to 200 characters")
    if ENTRY.strip() != ENTRY or not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
