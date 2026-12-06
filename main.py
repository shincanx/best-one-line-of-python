#!/usr/bin/env python3
"""Best One Line of Python — entry 1.

Writes the final one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""
import os

# The entry: a string is a rotation of another exactly when it shows up
# inside the doubled string — 'erbottlewat' is 'waterbottle' rotated by 3,
# so it must appear inside 'waterbottlewaterbottle'. One `in`, one `*`,
# no imports, no loops.
LINE = "print('erbottlewat' in 'waterbottle'*2)"

# Gate: entry.txt must be UTF-8 text of 1-500 characters, not only whitespace.
assert 1 <= len(LINE) <= 500 and LINE.strip(), "entry outside gate bounds"


def write_entry(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    # Path dibangun langsung dari $MAKEFUN_OUTPUT_DIR agar bisa dilacak
    # penjaga pre-submit (tanpa variabel perantara).
    with open(os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(out_dir)


if __name__ == "__main__":
    main()
