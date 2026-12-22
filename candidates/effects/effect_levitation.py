"""Levitation: small white clouds that puff up at the feet and float away overhead."""
from status import PREVIEW, SECONDS, drift, effect, film, paint

FRAMES = film("""
............ .....www.... .....www.... ............ .....www.... .....w.w.... ............
............ ...wwwwww... ...wwwwww... .....www.... ...wwwwww... ...w..w.w... .....w......
.....ww..... ..wwwwwwwl.. ..wwwwwwwl.. ...wwwwwww.. ..wwwwwwwl.. ......w..l.. ............
...wwwwww... .wwwwwwwwwl. .wwwwwwwwwl. .wwwwwwwwwl. .wwwwwwwwwl. .w.ww..w..l. ..w......w..
..wwwwwwll.. wwwwlwwwwlwl wwwwlwwwwlwl wwwwwlwwwwwl wwwwlwwwwlwl w...l.ww.l.l ............
...llbbbb... lwwwwwwlllll lwwwwwwlllll wwwwwwwwllwl lwwwwwwlllll .ww..w.l.l.. .......l....
............ .lllwllllbb. .lllwllllbb. llwwwlllllll .lllwllllbb. ..l.w..l.b.. .l........b.
............ ...bb.bbb... ...bb.bbb... ..bbb.bbbb.. ...bb.bbb... ....b..b.... ............
""")


def texture():
    return paint(FRAMES, {"w": "ffffff", "l": "c4e6f8", "b": "84bce0"})


PARTICLE = effect("effect_levitation", FRAMES,
                  drift([0, 1, 0], "Math.random(0.7, 1)", center=0.25, half=(0.5, 0.15, 0.5)), size=0.22,
                  lifetime="Math.random(1.5, 2)", rate=5)
