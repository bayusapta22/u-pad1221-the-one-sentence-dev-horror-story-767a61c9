#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story — make.fun entry.

Writes one horror story for developers (one sentence, <=200 chars)
to /output/entry.txt.
"""

import os
import stat

STORY = (
    "On Friday night I deployed to production with no backup, and as the "
    "database died the only copy of the rollback plan was in the chat of "
    "the engineer who had just quit."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(STORY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
