#!/usr/bin/env python3
"""One Line, One Excuse -- make.fun bounty u-gendhis-one-line-one-excuse-cf344000.

Writes exactly one funny excuse sentence (at most 200 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt. Python 3.13 standard library only,
deterministic, no network, no randomness.

The program never writes into its own repository directory. If the resolved
output directory is the repository directory or lies inside it, the program
refuses and exits 0 without writing anything. Any failure at all exits 0
silently, so a bad environment can never leave a stray file behind.
"""

import os
import sys
import tempfile

LINE = (
    "We are delaying the launch because the villain escaped the game, "
    "got a job in our HR department, and keeps rejecting our own patches."
)
# The joke: the delay is caused by the game itself. The villain escapes,
# infiltrates the studio, and ends up gatekeeping the release -- three
# escalating beats in one breath, told in the flat voice of a studio
# statement quietly falling apart. The final beat is the punchline: the
# patches the studio needs to ship are being vetoed by its own villain.

MAX_CHARS = 200

_HERE = os.path.dirname(os.path.abspath(__file__))


def _validate_entry(text):
    """Return the cleaned entry line, or None when it is not a valid entry.

    Strips carriage returns and surrounding whitespace, then requires a
    non-empty single line of at most 200 characters.
    """
    if not isinstance(text, str):
        return None
    cleaned = text.replace("\r", "").strip()
    if not cleaned:
        return None
    if len(cleaned) > MAX_CHARS:
        return None
    if "\n" in cleaned:
        return None
    try:
        cleaned.encode("utf-8")
    except UnicodeEncodeError:
        return None
    return cleaned


def _inside_repo(path):
    """True when path is the repo directory or lies inside it."""
    try:
        resolved = os.path.realpath(path)
    except Exception:
        return True
    repo = os.path.realpath(_HERE)
    return resolved == repo or resolved.startswith(repo + os.sep)


def main():
    try:
        entry = _validate_entry(LINE)
        if entry is None:
            return 0

        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or ""
        if not out_dir.strip():
            out_dir = tempfile.mkdtemp(prefix="duskline-one-excuse-")
        if _inside_repo(out_dir):
            return 0

        os.makedirs(out_dir, exist_ok=True)
        target = os.path.join(out_dir, "entry.txt")
        if _inside_repo(target):
            return 0

        with open(target, "w", encoding="utf-8", newline="") as handle:
            handle.write(entry)
        with open(target, "r", encoding="utf-8") as handle:
            written = handle.read()
        if written != entry:
            try:
                os.remove(target)
            except Exception:
                pass
            return 0
    except Exception:
        return 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
