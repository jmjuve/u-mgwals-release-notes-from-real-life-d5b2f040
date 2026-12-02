#!/usr/bin/env python3
"""Release Notes From Real Life — one brutally honest changelog line.

Builds a single changelog entry for an everyday habit (the nightly
fridge raid) out of labelled parts, validates it against the 160
character cap, and writes it to out/entry.txt (or $MAKEFUN_OUTPUT_DIR).
"""

import os
import sys


MAX_CHARS = 160
EM_DASH = "\u2014"  # the changelog separator: one char, three UTF-8 bytes


class ChangelogLine:
    """Assemble one release-note line from version, fix and ticket."""

    def __init__(self, version, fix_summary, punchline, ticket):
        self.version = version
        self.fix_summary = fix_summary
        self.punchline = punchline
        self.ticket = ticket

    def render(self):
        body = "Fixed: {}; {}.".format(self.fix_summary, self.punchline)
        return "{} {} {} [{}]".format(self.version, EM_DASH, body, self.ticket)

    def validate(self, line):
        if not line.strip():
            raise ValueError("changelog line must not be blank")
        if len(line) > MAX_CHARS:
            raise ValueError(
                "changelog line is {} chars, over the {} cap".format(
                    len(line), MAX_CHARS
                )
            )
        if "\n" in line:
            raise ValueError("changelog line must be a single line")
        return line


def build_entry():
    note = ChangelogLine(
        version="v1.4.2",
        fix_summary="fridge opened 11 times in one evening",
        punchline="contents unchanged, hope remains unfixed",
        ticket="BUG-0918",
    )
    return note.validate(note.render())


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "./out")
    os.makedirs(out_dir, exist_ok=True)
    entry = build_entry()
    target = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the gate counts characters, keep it exactly 107.
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(entry)
    print("wrote {} chars to {}".format(len(entry), target))


if __name__ == "__main__":
    try:
        main()
    except ValueError as exc:
        print("error: {}".format(exc), file=sys.stderr)
        sys.exit(1)
