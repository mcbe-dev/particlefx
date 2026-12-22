"""Simple nausea: a sickly green swirl that rocks."""
from status import PREVIEW, SECONDS, bloom, hover, paint, simple

FRAMES = bloom("""
.ggggg.
g.....d
g.gg..d
g.g...d
g.gddd.
g......
.gggd..
""")


def texture():
    return paint(FRAMES, {"g": "8cc23c", "d": "54802a"})


PARTICLE = simple("simple_nausea", FRAMES,
                  hover(rise=0.2, sway=0.1, rotation="Math.sin(variable.particle_age * 400) * 40"))
