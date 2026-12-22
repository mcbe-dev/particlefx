"""Nausea: purple and green swirls that turn and sway around the head."""
from status import PREVIEW, SECONDS, effect, film, orbit, paint

FRAMES = film("""
........ ........ ..gggg.. ..gggg.. ..gggg.. ..gg....
........ ..ggg... .g....p. .g....p. .g....p. ........
...gg... .g...p.. g..pp..p g..pp..p g......p g......p
..g..p.. .g.p.p.. g.p..p.p g.p..p.p g......p .......p
....p... .g..p... g.p.pp.p g.p....p g.p....p ........
........ ..g..... g..p...p g..p...p g..ppppp ....p...
........ ........ .g....p. .g.....p .g...... ........
........ ........ ..gggp.. ..gggpp. ..gg.... ........
""")


def texture():
    return paint(FRAMES, {"g": "9bc46a", "p": "a34a94"})


MOTION = orbit(0.45, 150, low=1.2, high=1.8)
MOTION["minecraft:particle_motion_parametric"]["rotation"] = "variable.particle_age * -260"
PARTICLE = effect("effect_nausea", FRAMES, MOTION, size=0.16, lifetime="Math.random(1.2, 1.7)", rate=4)
