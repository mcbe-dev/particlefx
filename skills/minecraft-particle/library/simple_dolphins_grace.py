"""Simple dolphin's grace: a small leaping dolphin."""
from status import PREVIEW, SECONDS, bloom, paint, simple

FRAMES = bloom("""
....s....
..ssssb..
.skssssb.
sswwwbsbb
.......sb
......bb.
""")


def texture():
    return paint(FRAMES, {"s": "9fb8d6", "b": "5c7a9e", "w": "e6eef6", "k": "1e2a3a"})


PARTICLE = simple("simple_dolphins_grace", FRAMES)
