"""Proud Cat entry: copy the bundled wordless illustration to /output."""
import os
import shutil
import sys


PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    with open(source, "rb") as fh:
        head = fh.read(8)
    size = os.path.getsize(source)
    if head != PNG_MAGIC or not (0 < size <= MAX_BYTES):
        raise ValueError(f"entry.png invalid: size={size}")
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(here, "output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    tmp = dest + ".tmp"
    shutil.copyfile(source, tmp)
    os.replace(tmp, dest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
