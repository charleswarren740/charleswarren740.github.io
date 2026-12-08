"""Convert source photographs into the WebP files the pages expect.

Usage:
    python tools/images.py                 # every file in assets/img/src
    python tools/images.py --width 2000    # larger output for the hero

Drop full-resolution originals in assets/img/src/, run this, and copy the
printed <img> tag over the placeholder tag in the page.
"""

import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "assets" / "img" / "src"
OUT = ROOT / "assets" / "img"
MAX_WIDTH = 1600
QUALITY = 82


def convert(path, max_width, out_dir):
    with Image.open(path) as img:
        img = img.convert("RGB")
        if img.width > max_width:
            height = round(img.height * max_width / img.width)
            img = img.resize((max_width, height), Image.LANCZOS)
        target = out_dir / (path.stem + ".webp")
        img.save(target, "WEBP", quality=QUALITY, method=6)
        return target, img.width, img.height


def main(argv):
    max_width = MAX_WIDTH
    if "--width" in argv:
        max_width = int(argv[argv.index("--width") + 1])

    if not SRC.is_dir():
        print(f"No source folder yet: {SRC}")
        print("Create it and add your photographs, then run this again.")
        return 0

    sources = sorted(
        p for p in SRC.iterdir() if p.suffix.lower() in {".jpg", ".jpeg", ".png", ".webp"}
    )
    if not sources:
        print(f"{SRC} is empty — nothing to convert.")
        return 0

    for path in sources:
        before = path.stat().st_size
        target, width, height = convert(path, max_width, OUT)
        after = target.stat().st_size
        ratio = after / before if before else 0
        assert target.exists() and after > 0, f"conversion produced no data for {path.name}"
        print(f"{path.name} -> {target.name}  {width}x{height}  "
              f"{before // 1024} kB -> {after // 1024} kB ({ratio:.0%})")
        if after > 400 * 1024:
            print("    warning: over 400 kB, consider a smaller --width or a tighter crop")
        print(f'    <img src="assets/img/{target.name}" width="{width}" height="{height}" alt="">')
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
