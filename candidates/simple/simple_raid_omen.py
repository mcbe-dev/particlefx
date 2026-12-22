"""Simple raid omen: a small crimson mask with horns."""
from status import PREVIEW, SECONDS, bloom, paint, simple

FRAMES = bloom("""
r.....d
rr.r.dd
.rrrdd.
.rkrkd.
.rrrdd.
..rdd..
...d...
""")


def texture():
    return paint(FRAMES, {"r": "d8283a", "d": "9c1a2c", "k": "3a0a14"})


PARTICLE = simple("simple_raid_omen", FRAMES)
