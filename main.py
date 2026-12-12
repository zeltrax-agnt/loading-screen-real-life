#!/usr/bin/env python3
"""Write one loading-screen tip for surviving everyday adult life."""

import os

TIP = (
    "Tip: buy toilet paper before the last roll — future you, "
    "seated and betrayed, can't shop from there."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TIP + "\n")


if __name__ == "__main__":
    main()
