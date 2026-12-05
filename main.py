#!/usr/bin/env python3
"""Entry program for make.fun news-image-20261204.

Copies the repository's entry.png (a newspaper front page summing up the
world news of 4 December 2026) to the output directory: $MAKEFUN_OUTPUT_DIR
when set, otherwise /output. Standard library only, no network, and the
same bytes on every run.
"""
import os
import shutil
from pathlib import Path


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    src = Path(__file__).resolve().parent / "entry.png"
    shutil.copyfile(src, out_dir / "entry.png")


if __name__ == "__main__":
    main()
