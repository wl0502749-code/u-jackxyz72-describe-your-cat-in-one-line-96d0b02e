#!/usr/bin/env python3
"""Write one line describing a cat to /output/entry.txt."""

import os
from pathlib import Path

LINE = (
    "Miso, a cross-eyed calico with one white sock, sleeps in the unplugged "
    "rice cooker, then at 5:47 a.m. carries one warm sock to her water bowl, "
    "dunks it, and yowls until we fish it out."
)


def main() -> None:
    output = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
