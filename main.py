#!/usr/bin/env python3
"""Write the single entry image: a Shiba barista's perfect pour.

The picture is one clear moment. A Shiba Inu in a cream shirt and dark
green barista apron stands behind a warm wooden cafe counter, eyes
narrowed on the cup, tongue tip poking out in concentration, pouring a
thin stream of steamed milk from a steel pitcher into a big ceramic cup.
The rosetta blooming on the coffee is the punchline: this dog takes the
latte art sprint deadly seriously, and he is winning it.
"""

import os
import shutil
import sys


def source_image():
    """Locate entry.png beside this file, wherever the program runs."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.png")


def output_path():
    """Return the harness output path, creating its directory."""
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.png")


def main():
    src = source_image()
    if not os.path.isfile(src):
        print(f"missing entry image: {src}", file=sys.stderr)
        return 1
    dst = output_path()
    # Byte-for-byte copy: the judged image is exactly the bundled one.
    shutil.copyfile(src, dst)
    print(f"wrote {dst} ({os.path.getsize(dst)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
