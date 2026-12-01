"""Sell Ice to a Penguin in One Line - reviser rewrite for @walta-exchange (Akun 1).

The entry line is assembled from named fragments so the text lives in
small labelled pieces instead of one long literal, then validated
(length 109, sha256 pinned) before it is written to entry.txt inside
MAKEFUN_OUTPUT_DIR (default /output).

Pure standard library only. No network, no secrets, no arguments,
no file reads.
"""

import hashlib
import os

# Named fragments of the single-line pitch.
FRAG_HOOK = "This cube summered in the Sahara"
FRAG_PROOF = "and still hasn't melted"
FRAG_PITCH = "buy the ice with a better travel history than you."
EM_DASH = "\u2014"

EXPECTED_LENGTH = 109
EXPECTED_SHA256 = (
    "6504b919ab34c095a5b60f1dc2e94c4ea178360c6922dc72d0a9302b64ba299a"
)


def assemble_line():
    """Join the named fragments into the one-line entry."""
    return " ".join([FRAG_HOOK, FRAG_PROOF, EM_DASH, FRAG_PITCH])


def line_sha256(text):
    """Return the sha256 hex digest of the entry text."""
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def validate_line(text):
    """Check length and digest; raise if the line drifted by even a byte."""
    if len(text) != EXPECTED_LENGTH:
        raise ValueError(
            "entry length %d, expected %d" % (len(text), EXPECTED_LENGTH)
        )
    if line_sha256(text) != EXPECTED_SHA256:
        raise ValueError("entry sha256 mismatch")
    return text


def resolve_output_dir():
    """Return the output directory from the environment, or /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def write_entry(out_dir, text):
    """Write text directly to entry.txt and set mode 0644 (no atomic write)."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    os.chmod(path, 0o644)
    return path


def main():
    line = validate_line(assemble_line())
    write_entry(resolve_output_dir(), line)


if __name__ == "__main__":
    main()
