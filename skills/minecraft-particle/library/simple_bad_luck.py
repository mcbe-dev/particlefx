"""Simple bad luck: a withered clover with a leaf missing."""
from status import PREVIEW, SECONDS, bloom, drift, paint, simple

FRAMES = bloom("""
.gg....
ghg....
gggd.g.
..ddd..
gggdggg
ggg.ggg
.gg.gg.
""")


def texture():
    return paint(FRAMES, {"g": "b89a3c", "h": "e8d88a", "d": "705620"})


PARTICLE = simple("simple_bad_luck", FRAMES, drift([0, -1, 0], "Math.random(0.2, 0.4)", center=1))
