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
    # Read back and enforce the gate: 1-200 UTF-8 characters, one line.
    # A bad write must fail loudly here, not silently pass a bad file on.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE or not 1 <= len(written) <= 200 or "\n" in written:
        raise SystemExit("entry.txt failed the gate check")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
