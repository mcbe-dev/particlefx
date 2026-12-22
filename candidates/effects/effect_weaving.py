"""Weaving: spider webs spun strand by strand that then sag and fall apart."""
from status import PREVIEW, SECONDS, drift, effect, film, paint

FRAMES = film("""
w........ w.......w w..lll..w w..lll..w w..l.l..w w.......w .........
.w....... .w.....w. .wl...lw. .wl...lw. .w....lw. .w.....w. .w....w..
..w...... ..w...w.. .lw...wl. .lw.l.wl. .lw.l.w.. ..w...... .........
...w..... ...w.w... l..w.w..l l..w.w..l l..w.w... ...w.w... ....w....
....w.... ....w.... l...w...l l.l.w.l.l ..l.w.l.l ....w.... w.......w
.....w... ...w.w... l..w.w..l l..w.w..l l....w..l .....w... .........
......w.. ..w...w.. .lw...wl. .lw.l.wl. ..w.l.wl. ..w...w.. ..l......
.......w. .w.....w. .wl...lw. .wl...lw. .wl....w. .......w. ......w..
........w w.......w w..lll..w w..lll..w w..ll...w w........ .........
""")


def texture():
    return paint(FRAMES, {"w": "ffffff", "l": "cfc6ba"})


PARTICLE = effect("effect_weaving", FRAMES, drift([0, -1, 0], 0, acceleration=(0, -0.15, 0)), size=0.22,
                  lifetime="Math.random(1.2, 1.6)", rate=4, lit=True)
