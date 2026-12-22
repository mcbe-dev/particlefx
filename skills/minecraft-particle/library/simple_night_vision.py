"""Simple night vision: a crescent moon with a star."""
from status import PREVIEW, SECONDS, bloom, paint, simple

FRAMES = bloom("""
..yy...
.yy....
yy...h.
yy..hhh
yyo..h.
.yyooy.
..ooo..
""")


def texture():
    return paint(FRAMES, {"y": "ffe678", "h": "fffce0", "o": "d8a83c"})


PARTICLE = simple("simple_night_vision", FRAMES)
