"""Oozing: little slimes that drop off the body and splat on the floor."""
from status import PREVIEW, SECONDS, drift, effect, film, paint

FRAMES = film("""
........ .llllll. ..llll.. .llllll. ........ ........ ........ ........
..llll.. lhhlllmm .lhhlmm. lhhlllmm ........ ........ ........ ........
.lhhlmm. lhkllkmm .lkllkm. lhkllkmm ........ ........ ........ ........
.lkllkm. lllllmmm .lllllm. lllllmmm ........ ..llll.. ........ ........
.llkmmm. lllkmmmm .lllkmm. lllkmmmm ........ .lkhlkm. ........ ........
.mmmmdd. mmmmmmdd .lmmmmm. mmmmmmdd .llllll. .lllkmm. ........ ........
..dddd.. mmmmmddd .mmmmdd. mmmmmddd lhkllkmm .mmmmdd. .lhllmm. ..l..m..
........ .dddddd. ..dddd.. .dddddd. mmmmmddd ..dddd.. mmmmmddd .m.mm.d.
""")


def texture():
    return paint(FRAMES, {"h": "eaffe8", "l": "99ffa3", "m": "5cd070", "d": "2f8a48", "k": "123f22"})


MOTION = drift([0, -1, 0], 0, acceleration=(0, -5, 0), center=1.15, half=(0.6, 0.15, 0.6))
MOTION["minecraft:particle_motion_collision"] = {"collision_radius": 0.13, "collision_drag": 10}
PARTICLE = effect("effect_oozing", FRAMES, MOTION, size=0.14, lifetime="Math.random(1.2, 1.35)", rate=6)
