#!/usr/bin/env python3
"""One Razor-Sharp Contrarian Call — one-line entry for make.fun.

Writes the single contrarian 2027 prediction to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to /output/entry.txt).
Deterministic, no network, no randomness: two runs produce
byte-identical output.
"""
import os

LINE = (
    "In 2027, short every AI-agent token: agents will pay each "
    "other in stablecoins, so the tokens sold to humans buy "
    "nothing and go to zero."
)
MAX_CHARS = 200


def render() -> str:
    line = " ".join(LINE.split())
    if not line:
        raise ValueError("entry line is empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry line is {len(line)} chars, over {MAX_CHARS}")
    return line


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(render() + "\n")


if __name__ == "__main__":
    main()
