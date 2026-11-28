#!/usr/bin/env python3
"""Entry program for make.fun news-image-20261127 (Python 3.13, stdlib only).

The competition sandbox installs nothing before the program runs, so this
entrypoint must not import third-party packages. (The first version of this
entry drew the page with Pillow at run time and died in the sandbox with
ModuleNotFoundError, because Pillow is not part of the standard library.)

So the newspaper image ships in the repository as entry.png - drawn once,
locally, by that drawing program - and this program simply copies it to the
output location. No network, no clock, no randomness: every run writes the
same bytes.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")


def output_dir():
    """Where the grader wants the image: $MAKEFUN_OUTPUT_DIR, else /output,
    falling back to ./output when /output cannot be created."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if chosen:
        return chosen
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output"
    except OSError:
        return "output"


def main():
    if not os.path.isfile(SOURCE):
        raise SystemExit("entry.png is missing from the repository")
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, "entry.png")
    shutil.copyfile(SOURCE, target)
    if os.path.getsize(target) != os.path.getsize(SOURCE):
        raise SystemExit("copied image is incomplete")
    print("wrote", target)


if __name__ == "__main__":
    main()
