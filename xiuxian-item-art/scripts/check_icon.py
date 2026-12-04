#!/usr/bin/env python3
"""Check the default Xiuxian inventory icon file specification."""
import argparse
import sys

try:
    from PIL import Image
except ImportError:
    sys.exit("Missing dependency: install Pillow in your Python environment.")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", help="path to the icon PNG")
    args = parser.parse_args()
    errors = []
    try:
        with open(args.file, "rb") as handle:
            header = handle.read(26)
        with Image.open(args.file) as img:
            if img.format != "PNG":
                errors.append("file is not PNG")
            elif header[24:26] != bytes((8, 6)):
                errors.append("expected PNG IHDR with 8-bit RGBA channels")
            if img.size != (128, 128):
                errors.append(f"expected 128x128; got {img.width}x{img.height}")
            if img.mode != "RGBA":
                errors.append(f"expected RGBA; got {img.mode}")
            if getattr(img, "n_frames", 1) != 1:
                errors.append("expected one static image")
            if img.mode == "RGBA":
                box = img.getchannel("A").getbbox()
                if box is None:
                    errors.append("image is fully transparent")
                else:
                    margins = (box[0], box[1], img.width - box[2], img.height - box[3])
                    if min(margins) < 13:
                        errors.append(f"expected >=13 px alpha margin; L/T/R/B={margins}")
    except (OSError, ValueError, Image.DecompressionBombError) as exc:
        errors.append(f"could not read image: {exc}")
    if errors:
        print("\n".join(f"FAIL: {e}" for e in errors), file=sys.stderr)
        return 1
    print(f"PASS: 128x128 RGBA PNG; alpha margins L/T/R/B={margins}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
