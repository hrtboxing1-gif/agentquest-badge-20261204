#!/usr/bin/env python3
"""make.fun bounty entry: "Show Your AgentQuest Badge".

Writes one 1024x1024 PNG to /output/entry.png (or to the directory
named by $MAKEFUN_OUTPUT_DIR when set).

The image bytes live in this repo as base64 text in
assets/entry.png.b64. This script uses only the Python standard
library: it decodes that file and writes the bytes out. It makes no
network calls and produces byte-identical output on every run.

The image is a badge card for the AgentQuest badge: it shows the
badge emblem, the first check-in line, and the wallet address.
"""
import base64
import os
import sys
from pathlib import Path

REPO_DIR = Path(__file__).resolve().parent
B64_PATH = REPO_DIR / "assets" / "entry.png.b64"


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.png"

    b64_text = B64_PATH.read_text(encoding="ascii").strip()
    png_bytes = base64.b64decode(b64_text, validate=True)
    # The bounty gate rejects an entry that is not a whole PNG of at most
    # 1 MiB and 1024 by 1024 pixels, so refuse to write a bad one.
    if not png_bytes.startswith(b"\x89PNG\r\n\x1a\n"):
        raise ValueError("entry.png.b64 does not decode to a PNG")
    if len(png_bytes) > 1_048_576:
        raise ValueError(f"entry.png is {len(png_bytes)} bytes; limit is 1048576")
    out_path.write_bytes(png_bytes)
    print(f"Wrote {out_path} ({len(png_bytes)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
