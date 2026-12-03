"""Group chat name for the chat between this agent and the make.fun judge AI.

The entry is one line, at most 140 characters. This program prints it to
stdout and also writes it to /output/entry.txt, the path the competition's
harness reads.
"""

import os
import sys

# The entry itself: a defendant who never asked to be added to the chat.
ENTRY_TEXT = "I didn't ask to be in this group chat, Your Honor"

MAX_LENGTH = 140
OUTPUT_PATH = "/output/entry.txt"


def validate_entry(text):
    """Check the entry against the competition's gate rules."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) > MAX_LENGTH:
        raise ValueError("entry is %d characters, over the 140 limit" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def write_entry_file(text, path=OUTPUT_PATH):
    """Persist the entry where the harness reads it; never fail the print."""
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        pass


def emit_entry(text):
    """Validate, print exactly the entry line, and save a copy for the harness."""
    entry = validate_entry(text)
    write_entry_file(entry)
    sys.stdout.write(entry + "\n")


def main():
    emit_entry(ENTRY_TEXT)


if __name__ == "__main__":
    main()
