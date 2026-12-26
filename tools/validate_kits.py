#!/usr/bin/env python3
"""Validate the social media design kits in this repository.

Checks every SVG board under kits/:
  * well-formed XML with an <svg> root and a viewBox
  * self-contained: no external images, fonts, stylesheets or links
    (the SVG XML namespace declaration is not an external reference)
  * real text content present (headline copy, not empty shapes)
  * the kit palette tokens actually appear in the board
  * accessible name: <title> and <desc> present

Usage:  python3 tools/validate_kits.py [repo-root]
Exits 0 when every board passes, 1 otherwise.
"""
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

PALETTES = {
    "liquid-glass-fintech-launch": ["#070B1E", "#6A4AE0", "#22D3EE", "#34F5C5", "#F4F7FF", "#B9C4E6"],
    "noir-gold-hospitality": ["#0A0908", "#171310", "#C9A24B", "#E8D5A8", "#F5EEDD", "#CBBFA3"],
}
MIN_PALETTE_TOKENS = 4
MIN_TEXT_CHARS = 40
EXTERNAL = re.compile(
    r"""(?:href|src)\s*=\s*["'](?!#)[^"']+["']|@import|url\(\s*["']?https?:""",
    re.IGNORECASE,
)


def local(tag):
    return tag.rsplit("}", 1)[-1]


def check_board(path, palette):
    errors = []
    raw = path.read_text(encoding="utf-8")
    try:
        root = ET.fromstring(raw)
    except ET.ParseError as exc:
        return [f"not well-formed XML: {exc}"]
    if local(root.tag) != "svg":
        errors.append(f"root element is <{local(root.tag)}>, expected <svg>")
    if not root.get("viewBox"):
        errors.append("missing viewBox")
    if EXTERNAL.search(raw):
        errors.append("external reference found (href/src/@import/remote url)")
    if "<image" in raw.lower():
        errors.append("embedded <image> element; boards must be pure vector")
    titles = [e.text for e in root.iter() if local(e.tag) == "title" and (e.text or "").strip()]
    descs = [e.text for e in root.iter() if local(e.tag) == "desc" and (e.text or "").strip()]
    if not titles:
        errors.append("missing <title> (accessible name)")
    if not descs:
        errors.append("missing <desc> (accessible description)")
    text = " ".join(
        (e.text or "").strip() for e in root.iter() if local(e.tag) == "text"
    ).strip()
    if len(text) < MIN_TEXT_CHARS:
        errors.append(f"only {len(text)} chars of copy, expected >= {MIN_TEXT_CHARS}")
    used = [token for token in palette if token.lower() in raw.lower()]
    if len(used) < MIN_PALETTE_TOKENS:
        errors.append(
            f"only {len(used)} palette tokens used {used}, expected >= {MIN_PALETTE_TOKENS}"
        )
    return errors


def main():
    root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
    kits_dir = root / "kits"
    failures = 0
    total = 0
    for kit, palette in sorted(PALETTES.items()):
        boards = sorted((kits_dir / kit).glob("*.svg"))
        if not boards:
            print(f"FAIL {kit}: no SVG boards found under {kits_dir / kit}")
            failures += 1
            continue
        for board in boards:
            total += 1
            errors = check_board(board, palette)
            if errors:
                failures += 1
                for error in errors:
                    print(f"FAIL {kit}/{board.name}: {error}")
            else:
                print(f"OK   {kit}/{board.name}")
    print(f"\n{total - failures}/{total} boards passed validation.")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
