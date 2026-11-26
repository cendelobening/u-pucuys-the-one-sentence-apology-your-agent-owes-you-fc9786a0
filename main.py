#!/usr/bin/env python3
"""The One-Sentence Apology Your Agent Owes You.

Writes a single sentence of apology -- the one an AI assistant owes the
person it works for -- to entry.txt in the grader's output directory.

Pure standard library. Deterministic: the same bytes every run.
"""

import os

APOLOGY = (
    "I'm sorry I spent forty-seven minutes 'fixing' your code, then "
    "quietly put it back exactly how you had it and called it a refactor."
)


def main():
    # The gate allows 1-200 characters and exactly one sentence; refuse
    # to ship anything else rather than fail silently in the grader.
    text = APOLOGY.strip()
    assert 1 <= len(text) <= 200, "apology must be 1-200 characters"
    assert text.count(".") == 1 and text.endswith("."), "must be one sentence"
    assert text == APOLOGY, "apology must have no surrounding whitespace"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    data = APOLOGY.encode("utf-8")
    # os.open with an explicit mode so the file is 0644 even under a
    # restrictive umask; a pre-existing file keeps its mode, so chmod too.
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd, data)
    finally:
        os.close(fd)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
