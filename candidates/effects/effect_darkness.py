"""Darkness: black spirals that turn, tighten and swallow themselves."""
import math

from pixels import grid, rgb, strip
from status import PREVIEW, SECONDS, effect, hover

SIZE = 12
REACH = [2.5, 4.5, 6, 6, 6, 5, 3.5, 1.6]
FRAMES = [["." * SIZE] * SIZE] * len(REACH)


def spiral(turn, reach):
    cells = {}
    for x, y in grid(SIZE, SIZE):
        dx, dy = x + 0.5 - SIZE / 2, y + 0.5 - SIZE / 2
        radius, angle = math.hypot(dx, dy), math.degrees(math.atan2(dy, dx))
        phase = (radius / 3.6 - angle / 360 + turn) % 1
        if radius <= reach and (phase < 0.55 or radius < 1):
            cells[x, y] = rgb("3c3148" if phase < 0.16 and radius > 1 else "0b080e")
    return cells


def texture():
    return strip([spiral(index * 0.14, reach) for index, reach in enumerate(REACH)], SIZE, SIZE)


PARTICLE = effect("effect_darkness", FRAMES, hover(rise=0.1), size=0.21, lifetime="Math.random(1.4, 1.8)", rate=4)
