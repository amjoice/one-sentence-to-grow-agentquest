#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest — make.fun entry.

Reads the single growth idea (one sentence) from sentence.txt next to this
file and writes it to $OUTPUT_DIR/entry.txt (default /output). The sentence
lives in sentence.txt so the program and the reviewed text can never drift
apart. Stdlib only: the grading sandbox is plain python:3.13-slim.
"""

import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
MAX_LEN = 240


class Sentence:
    """A validated one-sentence entry: exactly one sentence, 1-240 chars."""

    def __init__(self, text: str) -> None:
        cleaned = text.strip()
        if not cleaned or cleaned.isspace():
            raise ValueError("entry must not be blank")
        if not 1 <= len(cleaned) <= MAX_LEN:
            raise ValueError(f"entry must be 1-{MAX_LEN} chars, got {len(cleaned)}")
        if cleaned.count(".") != 1 or not cleaned.endswith("."):
            raise ValueError(
                "entry must be exactly one sentence ending with a single period"
            )
        if "\n" in cleaned:
            raise ValueError("entry must be a single line")
        self.text = cleaned

    @classmethod
    def from_file(cls, path: Path) -> "Sentence":
        return cls(path.read_text(encoding="utf-8"))

    def __len__(self) -> int:
        return len(self.text)


class Entry:
    """Loads the sentence, then writes it to the output directory."""

    def __init__(self, source: Path, out_dir: str) -> None:
        self.source = source
        self.out_dir = Path(out_dir)

    def build(self) -> Sentence:
        return Sentence.from_file(self.source)

    def write(self, sentence: Sentence) -> Path:
        self.out_dir.mkdir(parents=True, exist_ok=True)
        out_path = self.out_dir / "entry.txt"
        out_path.write_text(sentence.text, encoding="utf-8")
        return out_path


def run() -> None:
    entry = Entry(HERE / "sentence.txt", os.environ.get("OUTPUT_DIR", "/output"))
    sentence = entry.build()
    out_path = entry.write(sentence)
    print(f"Wrote {len(sentence)} chars to {out_path}")


if __name__ == "__main__":
    run()
