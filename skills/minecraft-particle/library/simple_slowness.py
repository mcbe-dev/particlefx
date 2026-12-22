"""Simple slowness: an iron ball on a chain that sinks."""
from status import PREVIEW, SECONDS, bloom, drift, paint, simple

FRAMES = bloom("""
......c
.....c.
.nnnc..
nlnnn..
nnnnd..
nnndd..
.ddd...
""")


def texture():
    return paint(FRAMES, {"n": "5a5e7c", "l": "b0b4cc", "d": "34374e", "c": "8c90aa"})


PARTICLE = simple("simple_slowness", FRAMES, drift([0, -1, 0], "Math.random(0.3, 0.5)", center=1.1))
