"""Conduit power: sea hearts inside a turning cyan frame that orbit the body."""
from status import PREVIEW, SECONDS, effect, film, orbit, paint

FRAMES = film("""
........ ...lm... lll..mmm ...lm... lll..mmm ........
...lm... ..l..m.. l......m ..l..m.. l......m l......m
..l..m.. .l.ww.m. l..ww..m .l.ww.m. l..ww..m ........
.l.wc.m. l.wccc.m ..wccc.. l.wwwc.m ..wccc.. ...wc...
.m.cc.d. m.wccb.d ..wccb.. m.wwcb.d ..wccb.. ...cb...
..m..d.. .m.cb.d. m..cb..d .m.cb.d. m..cb..d ........
...md... ..m..d.. m......d ..m..d.. m......d m......d
........ ...md... mmm..ddd ...md... mmm..ddd ........
""")


def texture():
    return paint(FRAMES, {"w": "e8ffff", "c": "2fd6e4", "b": "1172a8", "l": "d8c8a0", "m": "a88f64", "d": "6e5a3c"})


PARTICLE = effect("effect_conduit_power", FRAMES, orbit(0.7, 170, rise=0.15, low=0.3, high=1.4), size=0.16,
                  lifetime="Math.random(1.2, 1.6)", rate=5)
