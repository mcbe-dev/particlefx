"""Simple health boost: an empty red heart outline."""
from status import PREVIEW, SECONDS, bloom, paint, simple

FRAMES = bloom("""
.rr.rr.
r..r..r
r.....r
.r...r.
..r.r..
...r...
""")


def texture():
    return paint(FRAMES, {"r": "f0242e"})


PARTICLE = simple("simple_health_boost", FRAMES)
