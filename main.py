"""Deterministic one-line entry writer (standard library only, no network, no randomness).

Output: entry.txt, at most 200 chars, exactly one line, no trailing newline.
"""
import os
import sys


# The entry is fixed at import time: no arguments, no randomness, no I/O besides entry.txt.
ENTRY = 'My dumbbells filed a restraining order, my gym bag joined a union, and my legs have formally seceded from my body, so today is a rest day.'


MAX_CHARS = 200


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp_path = os.path.join(out_dir, ".entry.txt.tmp.%d" % os.getpid())
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp_path, path)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if not written or not written.strip() or len(written) > MAX_CHARS or written != ENTRY:
        raise SystemExit("entry.txt failed read-back check")
    sys.stdout.write(ENTRY)


if __name__ == "__main__":
    main()
