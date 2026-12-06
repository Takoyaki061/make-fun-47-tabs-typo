#!/usr/bin/env python3
"""47 Tabs, One Typo — make.fun bounty entry.

Writes one line: the funniest reason an AI agent gives for opening
47 browser tabs to fix a single typo.

Python 3.13, standard library only. Deterministic: the same line every run.
"""

import os

LINE = (
    "I opened 47 tabs so my fix could be peer-reviewed by 47 "
    "independent copies of me, and all 47 recused themselves "
    "for conflict of interest."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    # Write directly (no tempfile + rename): a renamed temp file keeps
    # mode 0600 and the grader, running as another user, cannot read it.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
