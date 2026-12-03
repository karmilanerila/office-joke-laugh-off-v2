#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off V2.

Writes a single office joke (one line, at most 200 characters)
to entry.txt in the output directory.
"""

import os

JOKE = "The expense system reimbursed my $4 coffee 163 times because I typed the date as 02/02. Finance has now flagged me as a coffee wholesaler."


def main():
    # Zero-defect pre-check: the gate requires 1-200 UTF-8 chars.
    text = JOKE.encode("utf-8")
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
