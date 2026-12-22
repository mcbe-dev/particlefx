"""Wind charged: wind balls that wind up tight, then burst into gusts."""
from status import PREVIEW, SECONDS, effect, film, hover, paint

FRAMES = film("""
........ ........ ..wwl... ..www... w..ww..l w......l
........ ..wwl... .w...l.. .wlllm.. ..w..l.. ........
...wl... .w...m.. w.wl..m. wlwwwlm. .w....m. ........
..w.m... .w.w.m.. w.w.m.m. wlwwmlm. w..ww..m w......m
..wm.... .w..m... w..m..m. wlwmmlm. w..mm..d ........
........ ..l..... .l...m.. .lllmd.. .l....d. ........
........ ........ ..lmm... ..mmd... ..l..d.. ........
........ ........ ........ ........ m..dd..d m......d
""")


def texture():
    return paint(FRAMES, {"w": "ffffff", "l": "dbe2ff", "m": "9fb0f0", "d": "6474b8"})


PARTICLE = effect("effect_wind_charged", FRAMES, hover(rise=0.1, rotation="variable.particle_age * -400"), size=0.18,
                  lifetime="Math.random(0.7, 1)", rate=6)
