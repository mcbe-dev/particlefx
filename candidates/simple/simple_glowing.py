"""Simple glowing: a pale burst of light."""
from status import PREVIEW, SECONDS, bloom, paint, simple

FRAMES = bloom("""
...y...
.y...y.
..www..
y.www.y
..www..
.y...y.
...y...
""")


def texture():
    return paint(FRAMES, {"w": "ffffff", "y": "fff6a8"})


PARTICLE = simple("simple_glowing", FRAMES)
