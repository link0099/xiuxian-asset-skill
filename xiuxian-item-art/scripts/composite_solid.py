#!/usr/bin/env python3
"""Composite a transparent PNG over an exact RGB color without changing its size."""
import argparse
import re
import sys
from io import BytesIO

try:
    from PIL import Image
except ImportError:
    sys.exit("Missing dependency: install Pillow in your Python environment.")


def composite(source, target, color):
    if not re.fullmatch(r"#?[0-9a-fA-F]{6}", color):
        raise ValueError("expected a six-digit RGB color such as #243447")
    hexcolor = color.lstrip("#")
    rgb = tuple(int(hexcolor[i:i+2], 16) for i in (0, 2, 4))
    with Image.open(source) as image:
        if image.format != "PNG" or getattr(image, "n_frames", 1) != 1:
            raise ValueError("expected a single-frame PNG")
        fg = image.convert("RGBA")
        low, high = fg.getchannel("A").getextrema()
        if low != 0 or high == 0:
            raise ValueError("expected both fully transparent pixels and visible artwork")
        bg = Image.new("RGBA", fg.size, (*rgb, 255))
        rendered = Image.alpha_composite(bg, fg).convert("RGB")
        encoded = BytesIO()
        rendered.save(encoded, format="PNG")
    # Never overwrite a source or an existing deliverable.
    with open(target, "xb") as handle:
        handle.write(encoded.getvalue())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", help="transparent input PNG")
    parser.add_argument("target", help="new opaque PNG; must not already exist")
    parser.add_argument("color", help="six-digit color, e.g. '#243447'")
    args = parser.parse_args()
    try:
        composite(args.source, args.target, args.color)
    except (OSError, ValueError, Image.DecompressionBombError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1
    print(f"PASS: created {args.target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
