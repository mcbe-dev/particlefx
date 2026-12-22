"""Simple instant damage: dark red minus signs that sink."""
from status import PREVIEW, SECONDS, bloom, drift, paint, simple

FRAMES = bloom("""
ddddddd
drrrrrd
ddddddd
""")


def texture():
    return paint(FRAMES, {"r": "f06a72", "d": "6e1420"})


PARTICLE = simple("simple_instant_damage", FRAMES, drift([0, -1, 0], "Math.random(0.3, 0.6)", center=1),
                  lifetime="Math.random(0.6, 0.9)", rate=9)
