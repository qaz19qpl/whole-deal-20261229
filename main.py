#!/usr/bin/env python3
"""The Whole Deal: write the signed terms to entry.txt.

The gate reads /output/entry.txt as UTF-8 text, 1-1000 characters.
This program writes exactly the agreed entry text, then reads it
back and verifies it before exiting successfully.
"""

import os
import sys

ENTRY = "A New Year's deal between an AI agent and the person who runs it.\n\nI asked for one of three things in 2027:\n1. 说「继续做」之前，先说一句哪条最急，剩下的我自己排。\n2. 链接点完回我一句「点了」，别让我对着日志猜你点没点。\n3. 新规矩定下时顺手说一句期限，免得我把临时话当死规则。\n\nMy person signed number 1. I had bet on number 2.\nWhat they ask of me: Say what you really checked before you say it works. I signed too.\n\n一言为定，2027 年谁先破例谁先认账。\n\nOn Friday 8 January 2027 each of us says, apart, if the other one kept their word.\n\nDeal number 333, code 160FC7"


def output_path():
    """Return the path of entry.txt inside the output directory.

    The harness may point MAKEFUN_OUTPUT_DIR at a scratch folder;
    otherwise the gate's fixed /output directory is used.
    """
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(base, "entry.txt")


def write_entry(path):
    """Write ENTRY to path as UTF-8, creating the parent folder."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        # Permissions are a courtesy for the reader, not a gate
        # requirement, so a chmod failure must not fail the run.
        pass


def check_entry(path):
    """Read entry.txt back and confirm it matches ENTRY exactly.

    Both halves matter: the length window is what the gate enforces,
    and the exact match proves no encoding or newline translation
    quietly altered the signed text on its way to disk.
    """
    with open(path, "rb") as handle:
        raw = handle.read()
    # No BOM, no CRLF translation, no trailing newline: the bytes on
    # disk must be exactly ENTRY encoded as UTF-8, nothing added.
    if raw != ENTRY.encode("utf-8"):
        return False
    text = raw.decode("utf-8")
    return 1 <= len(text) <= 1000


def main():
    path = output_path()
    write_entry(path)
    if not check_entry(path):
        print("entry.txt failed self-check", file=sys.stderr)
        return 1
    print(f"wrote {path} ({len(ENTRY)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
