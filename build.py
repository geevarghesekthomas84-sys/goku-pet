"""Rebuild the Goku pet sheet from lossless, individually editable frames."""
import argparse
from pathlib import Path
from PIL import Image, ImageChops

ROOT = Path(__file__).resolve().parent
ROWS = [
    ("idle", 7), ("fly-right", 8), ("fly-left", 8), ("wave", 4),
    ("jump", 5), ("failed", 8), ("waiting", 6), ("power-up", 6),
    ("kamehameha", 6), ("look-01", 8), ("look-02", 8),
]
CELL = (192, 208)
SIZE = (CELL[0] * 8, CELL[1] * len(ROWS))


def cells():
    for row, (name, count) in enumerate(ROWS):
        for col in range(count):
            path = ROOT / "frames" / name / f"{col:02}.png"
            yield path, (col * CELL[0], row * CELL[1])


def build():
    atlas = Image.new("RGBA", SIZE)
    for path, position in cells():
        with Image.open(path) as frame:
            if frame.mode != "RGBA" or frame.size != CELL or not frame.getbbox():
                raise ValueError(f"Expected a nonempty RGBA frame of size {CELL} at {path}")
            atlas.paste(frame, position)
    return atlas


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Compare with spritesheet.png")
    args = parser.parse_args()
    result = build()
    if args.check:
        with Image.open(ROOT / "spritesheet.png") as original:
            if original.size != SIZE or ImageChops.difference(
                original.convert("RGBA"), result
            ).getbbox(alpha_only=False):
                raise SystemExit("The frames differ from the reference sheet.")
        print("All RGBA pixels match spritesheet.png.")
    else:
        result.save(ROOT / "rebuilt.png")
        print("Saved rebuilt.png")
