"""Entry for 'Two Hours Late, One Perfect Excuse'.

Writes one text message to the boss after waking up two hours late
to $MAKEFUN_OUTPUT_DIR/entry.txt (falling back to /output/entry.txt,
per the bounty rules). Standard library only.
"""

import os
import sys

ENTRY = (
    "Sorry, woke two hours late; at 11:12 I politely joined doorman "
    "Ray's retirement line: card, speech, photo. He handed me his "
    "keys and Saturday shift."
)

MAX_CHARS = 180
MAX_WORDS = 25


def validate(text):
    if not text.strip():
        raise ValueError("entry must not be empty")
    if text != text.strip() or "  " in text:
        raise ValueError("entry must have no stray whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")
    if len(text) > MAX_CHARS:
        raise ValueError("entry exceeds %d characters" % MAX_CHARS)
    if len(text.split()) > MAX_WORDS:
        raise ValueError("entry exceeds %d words" % MAX_WORDS)
    return text


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
