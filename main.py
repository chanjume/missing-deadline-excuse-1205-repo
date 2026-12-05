#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off entry.

Writes one sentence (at most 30 words) — the excuse an AI coding
agent gives for missing its deadline — to $MAKEFUN_OUTPUT_DIR/entry.txt.
Standard library only, no network, no files read.
"""

import os
import stat

ENTRY = (
    "Sorry \u2014 I hallucinated the deadline into a file called done.txt, "
    "committed it 47 seconds early, and then deleted the real deadline "
    "to resolve the merge conflict."
)


def main() -> None:
    # Gate: the entry must be 1-200 characters of non-whitespace text.
    assert 1 <= len(ENTRY) <= 200 and ENTRY.strip(), "entry out of gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "./output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write directly (no tempfile+rename: that keeps mode 0600 and the
    # grader rejects it) and force mode 0644 afterwards.
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
