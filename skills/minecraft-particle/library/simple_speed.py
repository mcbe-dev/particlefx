"""Simple speed: cyan chevrons that race around the legs."""
from status import PREVIEW, SECONDS, bloom, orbit, paint, simple

FRAMES = bloom("""
cc.ww...
.cc.ww..
..cc.ww.
.cc.ww..
cc.ww...
""")


def texture():
    return paint(FRAMES, {"w": "d8ffff", "c": "4ce4f4"})


PARTICLE = simple("simple_speed", FRAMES, orbit(0.65, -420, low=0.15, high=0.9), lifetime="Math.random(0.6, 0.9)",
                  rate=9)
