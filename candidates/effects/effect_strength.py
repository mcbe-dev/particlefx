"""Strength: iron swords that thrust upward with a glint running up the blade."""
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
    return paint(FRAMES, {"w": "ffffff", "l": "dfe3e8", "m": "9aa2ac", "d": "3c4248", "b": "86602a"})


PARTICLE = effect("effect_strength", FRAMES, drift([0, 1, 0], "Math.random(1.2, 1.8)", drag=2.5, center=0.7),
                  size=0.17, lifetime="Math.random(0.8, 1.2)")
