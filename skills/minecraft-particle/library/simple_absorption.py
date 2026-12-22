"""Simple absorption: a small golden heart."""
from status import PREVIEW, SECONDS, bloom, paint, simple

FRAMES = bloom("""
.yy.yy.
yhyyyyo
yyyyyyo
.yyyyo.
..yyo..
...o...
""")


def texture():
    return paint(FRAMES, {"y": "f8dc3c", "h": "fffcd0", "o": "d09a18"})


PARTICLE = simple("simple_absorption", FRAMES)
