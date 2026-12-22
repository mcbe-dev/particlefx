"""Strength: gold swords that thrust upward with a glint running up the blade."""
from status import PREVIEW, SECONDS, drift, effect, film, paint

FRAMES = film("""
........ ......lm ......lm ......wm ......ww .......l
........ .....lmm .....lmm .....wwm .....wwm ........
.....lm. ....lmm. ....wmm. ....wmm. ....lmm. .....m..
....lm.. ...lmm.. ...wwm.. ...lmm.. ...lmm.. ........
...lm... d.lwm... d.lwm... d.lmm... d.lmm... ..l.....
.ddm.... .dwm.... .dlm.... .dlm.... .dlm.... ........
..d..... .bdd.... .bdd.... .bdd.... .bdd.... ..d.....
........ b..d.... b..d.... b..d.... b..d.... b.......
""")


def texture():
    return paint(FRAMES, {"w": "fffce0", "l": "ffdf4a", "m": "f0a800", "d": "a84f00", "b": "6e3312"})


PARTICLE = effect("effect_strength", FRAMES, drift([0, 1, 0], "Math.random(1.2, 1.8)", drag=2.5, center=0.7),
                  size=0.17, lifetime="Math.random(0.8, 1.2)")
