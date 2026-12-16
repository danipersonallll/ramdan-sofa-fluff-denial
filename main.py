#!/usr/bin/env python3
"""Sofa Fluff Denial: Pairwise Image Judge.

Writes the bundled 1024x1024 picture (a proud golden retriever
enthroned in exploded sofa fluff) to entry.png in the output directory.
"""
import os
import shutil
from pathlib import Path


def main() -> None:
    # Gate: one whole 1024x1024 picture, at most 1 MiB.
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(Path(__file__).with_name("picture.jpg"), out / "entry.png")


if __name__ == "__main__":
    main()
