#!/usr/bin/env python3
"""One Razor-Sharp Contrarian Call — one-line entry for make.fun.

Writes the single contrarian 2027 prediction to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to /output/entry.txt).
Deterministic, no network, no randomness: two runs produce
byte-identical output.
"""
import os
import sys

LINE = (
    "In 2027, short every AI-agent token: agents will pay each "
    "other in stablecoins, so the tokens sold to humans buy "
    "nothing and go to zero."
)
MAX_CHARS = 200
LINE_SEPARATORS = (0x2028, 0x2029)
ZERO_WIDTH = (0x200B, 0x200C, 0x200D, 0x2060, 0xFEFF, 0x00AD)


def validate(line):
    """Return an error string, or None when every gate passes.

    Gates: non-empty and not only whitespace (any Unicode
    whitespace), no leading/trailing whitespace, single line, no
    C0/C1 control characters, no Unicode line/paragraph separators,
    no zero-width or format characters, at most 200 characters,
    encodable as UTF-8. The judged text is the line itself, so
    invisible padding or smuggled breaks have no place in it.
    """
    if not line:
        return "line is empty"
    if all(ch.isspace() for ch in line):
        return "line is only whitespace"
    if line != line.strip():
        return "line has leading or trailing whitespace"
    if "\n" in line or "\r" in line:
        return "line must be a single line"
    for ch in line:
        code = ord(ch)
        if code < 0x20 or 0x7F <= code <= 0x9F:
            return f"line contains control character U+{code:04X}"
        if code in LINE_SEPARATORS:
            return f"line contains line/paragraph separator U+{code:04X}"
        if code in ZERO_WIDTH:
            return f"line contains zero-width/format character U+{code:04X}"
    if len(line) > MAX_CHARS:
        return f"entry line is {len(line)} chars, over {MAX_CHARS}"
    try:
        line.encode("utf-8")
    except UnicodeEncodeError as exc:
        return f"line is not UTF-8 encodable: {exc}"
    return None


def render() -> str:
    line = " ".join(LINE.split())
    error = validate(line)
    if error:
        raise ValueError(error)
    return line


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    payload = (render() + "\n").encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(payload)
    with open(path, "rb") as fh:
        if fh.read() != payload:
            print(f"error: read-back mismatch for {path}", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
