"""Freezing: ice crystals that branch out, turn slowly and shatter."""
from status import PREVIEW, SECONDS, effect, film, hover, paint

FRAMES = film("""
........ ........ ...w.... ..www... ..www... ..w.w...
........ ...w.... .w.l.w.. .w.l.w.. .w.l.w.. .......w
...w.... ..wl.... ..lll... w.lll.w. w.lwl.w. w.l.....
..wlw... .wlmlw.. wlmmmlw. wlmmmlw. wlwwwlw. ....m.w.
...w.... ...lw... ..lll... w.lll.w. w.lwl.w. .w......
........ ...w.... .w.l.w.. .w.l.w.. .w.l.w.. ...l..w.
........ ........ ...w.... ..www... ..www... w.......
........ ........ ........ ........ ........ ...w....
""")


def texture():
    return paint(FRAMES, {"w": "f2ffff", "l": "9eeeee", "m": "4fb2dc"})


PARTICLE = effect("effect_freezing_crystals", FRAMES,
                  hover(rise=-0.2, sway=0.05, rotation="variable.particle_age * 60 + variable.particle_random_1 * 90"),
                  size=0.16, lifetime="Math.random(1.2, 1.7)", rate=6)
