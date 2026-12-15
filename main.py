#!/usr/bin/env python3
"""One Line: The Funniest Reason You Are Running Late Today.

Writes exactly one late excuse to /output/entry.txt. The judge is a
comedy booker who has heard a thousand excuses and only laughs at
the sharp ones: first a genuinely funny excuse for being late
today, then unexpected (not traffic, not oversleeping, not a broken
alarm), memorable and quotable, vivid and specific, and tight
enough that the joke lands by the end of a single sentence.

So the excuse is not an alarm at all. It is the bathroom mirror
at the worst possible moment: the reflection looked so exhausted
that going back to bed stopped being laziness and became an act
of loyalty -- done on the reflection's behalf, the way you would
cover a sick colleague's shift without being asked. That small
act of solidarity with your own face is the unexpected turn, the
mirror is the vivid little scene, and "on its behalf" is the
quotable phrase a reader repeats to someone else the same day.
Every word before it only sets the trap; the last three spring it.

One line, 1-200 characters, no trailing newline. The grader runs
this program as user 65534, so the file is written directly to its
final path (no tempfile, whose 0600 mode the grader cannot read)
and chmodded 0644. Writing is deterministic: the same line, byte
for byte, on every run, with no network, no clock and no
randomness for a re-grade to trip over.
"""

import hashlib
import os
import sys

ENTRY = (
    "Sorry I'm late \u2014 my reflection in the bathroom mirror "
    "looked so exhausted this morning that I went back to bed "
    "on its behalf."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def validate(text):
    """The gate: UTF-8 text, 1-200 chars, not only whitespace, one line."""
    if not text or text != text.strip():
        raise ValueError("entry must not be empty or padded with whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the 200-char cap" % len(text))
    if not text.endswith("."):
        raise ValueError("entry must land as one finished sentence")
    if text.count(".") != 1:
        raise ValueError("entry must be a single sentence, no explaining after")
    text.encode("utf-8")
    return text


def write_entry(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    # Direct write + explicit mode: the grader (uid 65534) must be
    # able to read the file. No tempfile: mkstemp defaults to 0600.
    os.chmod(path, 0o644)


def main():
    text = validate(ENTRY)
    write_entry(OUTPUT_PATH, text)
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    print("wrote %d chars to %s" % (len(text), OUTPUT_PATH))
    print("sha256: %s" % digest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
