"""Blindness: dark eyes around the head that close for good."""
from status import PREVIEW, SECONDS, effect, film, orbit, paint

FRAMES = film("""
........ ........ ........ ........ ........ ........
..mmmm.. ..mmmm.. ........ ........ ........ ........
.mwwwwm. .mmmmmm. ..mmmm.. ........ ........ ........
mwwkkwwm mwwkkwwm .mmmmmm. m......m m......m m.......
mwwkkwwm mwwkkwwm mwwkkwwm mmmmmmmm mm....mm .......m
.mwwwwm. .mwwwwm. .mmmmmm. .mmmmmm. .mmmmmm. ..m.mm..
..mmmm.. ..mmmm.. ..mmmm.. .d.dd.d. .d.dd.d. .....d..
........ ........ ........ ........ ........ ........
""")


def texture():
    return paint(FRAMES, {"w": "b9b9c4", "k": "0c0c10", "m": "3a3a48", "d": "75758a"})


PARTICLE = effect("effect_blindness", FRAMES, orbit(0.5, 60, low=1.2, high=1.8), size=0.16,
                  lifetime="Math.random(1.1, 1.5)", rate=4)
