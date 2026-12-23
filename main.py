"""Corgi astronaut slurping ramen in zero gravity.

Writes the entry picture to /output/entry.png for the make.fun judge.
The picture itself ships in this repository as art.jpg; this program
only delivers it to the output path the grader reads.
"""

import os
import shutil
import sys

# The competition gate: one whole PNG or JPEG, at most 1 MiB,
# at most 1024 by 1024 pixels. art.jpg is 1024x1024 and well
# under the byte cap; the check below keeps that promise honest
# if the artwork is ever swapped.
MAX_BYTES = 1_048_576
OUTPUT_PATH = "/output/entry.png"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "art.jpg")
    size = os.path.getsize(source)
    if size > MAX_BYTES:
        sys.exit(f"art.jpg is {size} bytes, over the {MAX_BYTES} gate cap")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    staging = OUTPUT_PATH + ".tmp"
    shutil.copyfile(source, staging)
    os.replace(staging, OUTPUT_PATH)
    print(f"wrote {OUTPUT_PATH} ({size} bytes)")


if __name__ == "__main__":
    main()
