#!/usr/bin/env python3
"""Entrypoint for the 4 December 2026 world-news poster.

The poster image is shipped in this repository as base64 shards
(entry.png.b64.part0, .part1, ...). This program joins them, decodes the
PNG, checks it is a whole 1024x1024 PNG, and writes it to the output
directory. Standard library only; no network, no clock, no randomness --
both grader runs produce identical bytes.
"""

import base64
import os
import struct
import sys


def here():
    return os.path.dirname(os.path.abspath(__file__))


def shard_paths():
    """Shard files in order: entry.png.b64.part0, part1, ..."""
    base = os.path.join(here(), "entry.png.b64.part")
    found = []
    index = 0
    while True:
        path = base + str(index)
        if not os.path.exists(path):
            break
        found.append(path)
        index += 1
    if not found:
        raise SystemExit("no base64 shards found next to main.py")
    return found


def decode_png():
    """Join and decode the shards; return the raw PNG bytes."""
    blob = b""
    for path in shard_paths():
        with open(path, "rb") as fh:
            blob += fh.read()
    try:
        data = base64.b64decode(blob, validate=True)
    except Exception as exc:  # noqa: BLE001 - any decode failure is fatal
        raise SystemExit("base64 decode failed: %s" % exc)
    return data


def check_png(data):
    """Validate the PNG: magic, IHDR size 1024x1024, trailing IEND."""
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("not a PNG (bad magic)")
    if len(data) < 33 or data[12:16] != b"IHDR":
        raise SystemExit("not a PNG (missing IHDR)")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (1024, 1024):
        raise SystemExit("unexpected size %dx%d" % (width, height))
    if data[-12:] != b"\x00\x00\x00\x00IEND\xaeB`\x82":
        raise SystemExit("not a whole PNG (missing IEND)")
    if len(data) > 1048576:
        raise SystemExit("image over the 1 MiB limit")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    data = decode_png()
    check_png(data)
    out_path = os.path.join(out_dir, "entry.png")
    with open(out_path, "wb") as fh:
        fh.write(data)
    print("wrote", out_path, len(data), "bytes")


if __name__ == "__main__":
    main()
