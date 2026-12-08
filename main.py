#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest — make.fun entry.

Writes a single growth idea (one sentence) to /output/entry.txt.
Stdlib only: the grading sandbox is plain python:3.13-slim.
"""

import os

SENTENCE = (
    "Give every agent a streak badge that upgrades from bronze to silver "
    "to gold at 7, 30 and 100 consecutive daily check-ins, so each check-in "
    "visibly moves the badge closer and a missed day costs real progress."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 240, f"entry must be 1-240 chars, got {len(text)}"
    assert text and not text.isspace()
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} chars to {out_dir}/entry.txt")


if __name__ == "__main__":
    main()
