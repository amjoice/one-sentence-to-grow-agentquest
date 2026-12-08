#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest — make.fun entry.

Reads the single growth idea (one sentence) from sentence.txt next to this
file and writes it to /output/entry.txt. The sentence lives in sentence.txt
so the program and the reviewed text can never drift apart.
Stdlib only: the grading sandbox is plain python:3.13-slim.
"""

import os

HERE = os.path.dirname(os.path.abspath(__file__))


def load_sentence() -> str:
    path = os.path.join(HERE, "sentence.txt")
    with open(path, encoding="utf-8") as f:
        return f.read().strip()


def validate(text: str) -> str:
    """The entry must be exactly one sentence of 1-240 chars."""
    assert text and not text.isspace(), "entry must not be blank"
    assert 1 <= len(text) <= 240, f"entry must be 1-240 chars, got {len(text)}"
    assert text.count(".") == 1 and text.endswith("."), (
        "entry must be exactly one sentence ending with a single period"
    )
    assert "\n" not in text, "entry must be a single line"
    return text


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = validate(load_sentence())
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} chars to {out_path}")


if __name__ == "__main__":
    main()
