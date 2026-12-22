"""Weakness: grey swords that crack in the middle and drop."""
from status import PREVIEW, SECONDS, drift, effect, film, paint

FRAMES = film("""
......lm ......lm ........ ........ ........ ........
.....lmm .....lmm ......lm ........ ........ ........
....lmm. .....mm. .....lmm ......l. ........ ........
...lmm.. ...l.... .....mm. .....lmm ......lm ........
d.lmm... d.lm.... d.lm.... d.l..mm. d....mm. ......l.
.dlm.... .dlm.... .dlm.... .dlm.... .dl..... .....m..
.bdd.... .bdd.... .bdd.... .bdd.... .bdd.... ..d.....
b..d.... b..d.... b..d.... b..d.... b..d.... b.......
""")


def texture():
    return paint(FRAMES, {"l": "aeb5ae", "m": "7b837b", "d": "484d48", "b": "5a4634"})


PARTICLE = effect("effect_weakness", FRAMES, drift([0, -1, 0], 0.05, acceleration=(0, -0.6, 0), center=1.2,
                                                   half=(0.6, 0.5, 0.6)),
                  size=0.17, rate=4, lit=True)
