#!/usr/bin/env python3
"""Check catalogs/card-v1.json against the files in card/themes/.

Mirrors the rules Eagle applies before showing or applying a Wallet card theme:
schema 1, unique lowercase IDs, names in English, an image under card/themes/
on raw.githubusercontent.com, and a PNG of exactly 1200x757 whose size and
SHA-256 match the catalog. Run from the repository root.
"""
from pathlib import Path
import hashlib
import json
import re
import struct
import sys

ROOT = Path(__file__).resolve().parents[1]
PREFIX = "https://raw.githubusercontent.com/leonardob8777-bit/Eagle-Gallery/main/card/themes/"
ID = re.compile(r"^[a-z0-9-]{1,60}$")
MAX_BYTES = 4 * 1024 * 1024
# The first ten designs built into Eagle keep these IDs; the catalog must not reuse them.
RESERVED = {
    "midnight-orbit", "silver-rays", "polar-light", "golden-hour", "rose-prism",
    "electric-blue", "copper-glow", "forest-ridge", "ocean-current", "dusk-valley",
}


def png_size(data: bytes) -> tuple[int, int]:
    assert data[:8] == b"\x89PNG\r\n\x1a\n", "not a PNG"
    return struct.unpack(">II", data[16:24])


def main() -> int:
    catalog = json.loads((ROOT / "catalogs/card-v1.json").read_text())
    assert catalog.get("schemaVersion") == 1, "schemaVersion must be 1"
    themes = catalog["themes"]
    ids = [theme["id"] for theme in themes]
    assert len(ids) == len(set(ids)), "duplicate IDs"
    listed = set()
    for theme in themes:
        tid = theme["id"]
        assert ID.match(tid), f"{tid}: invalid ID"
        assert tid not in RESERVED, f"{tid}: reserved by Eagle's built-in designs"
        assert theme["names"].get("en", "").strip(), f"{tid}: missing English name"
        assert ID.match(theme["category"]), f"{tid}: invalid category"
        assert theme["categoryNames"].get("en", "").strip(), f"{tid}: missing English category"
        image = theme["image"]
        assert image.startswith(PREFIX) and image.endswith(".png"), f"{tid}: image must be under card/themes/"
        name = image[len(PREFIX):]
        assert "/" not in name, f"{tid}: nested image path"
        data = (ROOT / "card/themes" / name).read_bytes()
        listed.add(name)
        assert len(data) == theme["byteCount"] and 0 < len(data) <= MAX_BYTES, f"{tid}: byteCount"
        assert hashlib.sha256(data).hexdigest() == theme["sha256"], f"{tid}: sha256"
        assert png_size(data) == (1200, 757) == (theme["width"], theme["height"]), f"{tid}: must be 1200x757"
        if "source" in theme:
            assert theme["source"].startswith("https://"), f"{tid}: source must be https"
    extra = {p.name for p in (ROOT / "card/themes").glob("*.png")} - listed
    assert not extra, f"unlisted files in card/themes: {sorted(extra)}"
    print(f"PASS: {len(themes)} card themes, 1200x757 PNG, sizes and SHA-256 match")
    return 0


if __name__ == "__main__":
    sys.exit(main())
