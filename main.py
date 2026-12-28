#!/usr/bin/env python3
"""Write the router's one-line excuse for dropping a download at 99%."""

import os
import sys

EXCUSE = (
    "At 99% I dropped you: after 214 nights the printer finally "
    "answered my 3 a.m. messages, and I chose love over your "
    "'final_FINAL_v9'."
)
MAX_CHARS = 180


def output_dir():
    """Return the grader output folder, with a local fallback."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return configured
    if os.path.isdir("/output"):
        return "/output"
    beside_script = os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "output"
    )
    return beside_script


def main():
    line = " ".join(EXCUSE.split())
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters")
    if "99%" not in line:
        raise ValueError("entry must name the 99% moment")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    destination = output_dir()
    os.makedirs(destination, exist_ok=True)
    path = os.path.join(destination, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    print(f"wrote {len(line)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
