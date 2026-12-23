"""The Mosquito That Found You at 3 A.M.: one funny line to entry.txt.

The gate (sealed scorer): /output/entry.txt must be UTF-8 text of 1 to 100
characters, not only white space. Only a valid entry goes before the judge.

The line is 94 characters, a single sentence in the mosquito's own voice.
It names all three things the brief requires: the time (3 a.m.), the place
in the room (by the glowing phone charger), and the bite spot (your
scrolling thumb). The joke is the premise: at 3 a.m. the thumb is the only
thing in the room still awake, so of course the mosquito picks it.
"""

import os

LINE = (
    # The em dash is one Unicode character (U+2014) and counts as one
    # toward the 94; do not replace it with "--" or the count changes.
    "3 a.m., by the glowing phone charger, I bit your scrolling thumb "
    "\u2014 the only thing still awake."
)

MAX_CHARS = 100  # sealed gate: 1-100 chars, single line, not only white space
MIN_CHARS = 1  # explicit length floor, mirroring the gate's lower bound


def build_entry():
    """Return the mosquito's one line, exactly as it will be written out."""
    return LINE


def validate(text):
    """Enforce the gate; fail loudly instead of shipping an invalid entry."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if len(text) < MIN_CHARS:
        raise ValueError("entry must be at least %d character" % MIN_CHARS)
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d-character gate"
            % (len(text), MAX_CHARS)
        )
    return text


def main():
    text = validate(build_entry())
    # MAKEFUN_OUTPUT_DIR is the harness's variable; OUTPUT_DIR is the
    # fallback the local run uses, then the plain /output default.
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    # The grader collects outputs as another user, so the file must be
    # readable by everyone, not just the user the program runs as.
    os.chmod(path, 0o644)
    print("wrote %d-char line to %s" % (len(text), path))


if __name__ == "__main__":
    main()
