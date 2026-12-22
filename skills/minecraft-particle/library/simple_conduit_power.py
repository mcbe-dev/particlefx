"""Simple conduit power: a blue orb with a gold slit."""
from status import PREVIEW, SECONDS, bloom, paint, simple

FRAMES = bloom("""
..bbb..
.bcbbb.
bcbybbd
bbbybbd
bbboxbd
.bbbbd.
..ddd..
""")


def texture():
    return paint(FRAMES, {"b": "1c9cc8", "c": "a8f4ff", "d": "125f90", "y": "ffd84a", "o": "c8781c", "x": "125f90"})


PARTICLE = simple("simple_conduit_power", FRAMES)
