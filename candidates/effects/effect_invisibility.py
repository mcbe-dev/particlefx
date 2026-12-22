"""Invisibility: pale ghosts that lose their fill, then their outline."""
from status import PREVIEW, SECONDS, effect, film, hover, paint

FRAMES = film("""
..wwww.. ..wwww.. ..wwww.. ..wwww.. ..w.w... ....w...
.wwwwll. .wwwwll. .w.w.ll. .w....l. ......l. .w......
wwkwkwll wwkwkwll w.kwk.ll w.k.k..l w.k.k... ..k.....
wwkwkwll wwkwkwll wwk.kw.l w.k.k..l .......l .......l
wwwwwwll wwwwwwll w.w.w.ll w......l w....... ........
wwwwwlll wwwwwlll ww.w.l.l w......l .......l w.......
wwwwwlll wwwwwlll w.w.wlll w......l w....... ........
w.ww.l.l .ww.wl.l w.ww.l.l .ww.wl.l ..w..l.. .....l..
""")


def texture():
    return paint(FRAMES, {"w": "f6f6f6", "l": "bcc6d2", "k": "4a5364"})


PARTICLE = effect("effect_invisibility", FRAMES, hover(rise=0.25, sway=0.08), size=0.15, rate=5)
