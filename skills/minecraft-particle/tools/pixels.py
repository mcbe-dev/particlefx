"""Drawing helpers for particle textures. A frame is a dict {(x, y): (r, g, b, a)}."""
import math

from PIL import Image


def rgb(code, alpha=255):
    digits = code.lstrip("#")
    return tuple(int(digits[i:i + 2], 16) for i in (0, 2, 4)) + (alpha,)


def sprite(rows, palette):
    return {(x, y): rgb(palette[key]) for y, row in enumerate(rows) for x, key in enumerate(row) if key != "."}


def strip(frames, width, height):
    image = Image.new("RGBA", (width, height * len(frames)))
    for index, frame in enumerate(frames):
        for (x, y), color in frame.items():
            if 0 <= x < width and 0 <= y < height:
                image.putpixel((x, y + index * height), color)
    return image


def coverage(inside, x, y, samples=4):
    offsets = [(i + 0.5) / samples for i in range(samples)]
    return sum(inside(x + dx, y + dy) for dx in offsets for dy in offsets) / samples**2


def disc(cx, cy, radius):
    return lambda x, y: math.hypot(x - cx, y - cy) <= radius


def angle_of(x, y, cx, cy):
    return math.degrees(math.atan2(y - cy, x - cx)) % 360


def grid(width, height):
    return [(x, y) for y in range(height) for x in range(width)]
