#!/usr/bin/env python3
"""Write the keys' one-sentence excuse to entry.txt."""

import os
from pathlib import Path

SENTENCE = (
    "We locked ourselves in since your phone unlocks with a loving "
    "glance while we get dug from a linty pocket, dropped in wet grass, "
    "blamed, so sit outside with melting ice cream and miss us properly."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
