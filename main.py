"""Sell Ice to a Penguin in One Line - entry for @walta-exchange (Akun 1).

Writes one single-line ice pitch (109 characters, within the 1-199
gate) to entry.txt inside MAKEFUN_OUTPUT_DIR (default /output).

Pure standard library only. No network, no secrets, no arguments,
no file reads: the line lives in this file and nowhere else.
"""

import os

LINE = (
    "This cube summered in the Sahara and still hasn't melted "
    "\u2014 buy the ice with a better travel history than you."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
