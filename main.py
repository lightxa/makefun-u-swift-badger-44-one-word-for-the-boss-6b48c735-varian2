"""One Word for the Boss -- variant 2.

The entry word is "Blackhole": the boss who sucks in everything --
your ideas, your time, your emails, your weekends -- and nothing
ever comes back out. One concrete image, no setup needed: everyone
has worked for a black hole, and everyone has watched good work
vanish past its event horizon.

The program writes exactly that one word to /output/entry.txt.
Pure standard library, deterministic, no network, no input files.
"""

WORD = "Blackhole"

OUTPUT_PATH = "/output/entry.txt"

# The sealed gate: UTF-8 text of 1 to 30 characters, not only whitespace.
MAX_CHARS = 30


def validate(word):
    """Check the word against the competition gate before writing."""
    if not isinstance(word, str):
        raise TypeError("entry word must be a string")
    if not (1 <= len(word) <= MAX_CHARS):
        raise ValueError("entry word must be 1 to 30 characters")
    if not word.strip():
        raise ValueError("entry word must not be only whitespace")
    if any(ch.isspace() for ch in word):
        raise ValueError("entry must be exactly one word, no spaces")
    return word


def main():
    word = validate(WORD)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(word)
    return word


if __name__ == "__main__":
    main()
