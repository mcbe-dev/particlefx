"""Slowness: iron balls on a chain that drop to the floor with a dull bounce."""
from status import PREVIEW, SECONDS, drift, effect, film, paint

FRAMES = film("""
........c. .......cc. .......c.. .......... .......... ..........
.......cc. .......c.. ......cc.. .......... .......... ..........
......cc.. ......cc.. ......c... .......... .......... ..........
...nnnc... ...nnnc... ...nnnc... ...nnnn... ...nnnn... ...n..n...
..nlmmmn.. ..nlmmmn.. ..nlmmmn.. ..nlmmmn.. ..nlmmmn.. ..........
.nlwmmmdn. .nlwmmmdn. .nlwmmmdn. .nlwmmmdn. .nlwmmmdn. .n..m...n.
.nlmmmddn. .nlmmmddn. .nlmmmddn. .nlmmmddnc .nlmmmddn. ..........
.nmmmdddn. .nmmmdddn. .nmmmdddn. .nmmmdddnc .nmmmdddn. .n....d.n.
..nmdddn.. ..nmdddn.. ..nmdddn.. ..nmdddncc ..nmdddn.c ..........
...nnnn... ...nnnn... ...nnnn... ...nnnn.c. c.cnnnnccc c..n.n..c.
""")


def texture():
    return paint(FRAMES, {"w": "d2d6ea", "l": "9094b0", "m": "5e6280", "d": "41445c", "n": "1e2030", "c": "888ca8"})


MOTION = drift([0, -1, 0], 0, acceleration=(0, -5, 0), center=1.15, half=(0.6, 0.2, 0.6))
MOTION["minecraft:particle_motion_collision"] = {
    "collision_radius": 0.17, "collision_drag": 6, "coefficient_of_restitution": 0.25}
PARTICLE = effect("effect_slowness", FRAMES, MOTION, size=0.18, lifetime="Math.random(1.3, 1.6)", rate=4, lit=True)
