"""Wither: black roses that droop, shed their petals and turn to ash."""
from status import PREVIEW, SECONDS, drift, effect, film, paint

FRAMES = film("""
..lmm... ..lmm... ........ ........ ........ ........
.lmdmm.. .lmdmm.. ..lmm... ........ ........ ........
.mdrdm.. .mdrdm.. .lmdmm.. ...lm... ........ ........
.mmdmd.. .mmdmd.. .mdrdm.. ..lmdm.. ....m... ..a.....
..mmd... ..mmd... ..mmdd.. .m.rd.d. ..m.d... .....a..
...s..s. ...s..s. ...ss... ...ss... ...sa... ........
.s.ss... .s.ss... .s.s.s.. ...s.... .m.s..d. ...a....
..ss.... ..ss.... ..ss.... ..ss.a.. ..a.a... .a...a..
""")


def texture():
    return paint(FRAMES, {"l": "7d6a62", "m": "4c3d3a", "d": "231a1c", "r": "a08848", "s": "56603c", "a": "8f857c"})


PARTICLE = effect("effect_wither_roses", FRAMES, drift([0, -1, 0], "Math.random(0.1, 0.25)"), size=0.17,
                  lifetime="Math.random(1.2, 1.6)", rate=5, lit=True)
