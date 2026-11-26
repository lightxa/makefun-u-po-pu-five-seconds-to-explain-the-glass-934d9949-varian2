"""Five Seconds to Explain the Glass, variant 2.

A house cat gets five seconds to explain why the glass ended up on
the floor. The explanation is a single sentence, written to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

Python 3.13, standard library only, deterministic, no network.
"""

import os

# The cat's version of events: the glass was not knocked over, it was
# dealt with. Every pass by the table revealed a second cat living
# inside the glass, staring out. The only sensible response was
# eviction. One flat sentence, no apology, the joke landing on the
# final word.
ENTRY = (
    "Every time I walked past that glass, another cat stared back "
    "at me from inside it, so I evicted the intruder."
)

# Competition limits for the entry sentence.
MIN_LENGTH = 1
MAX_LENGTH = 200


def validate(entry: str) -> None:
    """Reject an entry that breaks the competition's shape rules."""
    if not MIN_LENGTH <= len(entry) <= MAX_LENGTH:
        raise ValueError("entry must be 1 to 200 characters")
    if entry.strip() != entry or not entry.strip():
        raise ValueError("entry must not be only whitespace")


def output_path() -> str:
    """Resolve the entry file location from the environment."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main() -> None:
    validate(ENTRY)
    with open(output_path(), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
