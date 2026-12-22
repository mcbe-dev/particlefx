"""Instant health: red hearts with a white cross that burst out of the body at once."""
from status import drift, effect, film, paint

PREVIEW = {"every": 1.3, "width": 2.2, "height": 2.6, "floor": 0.05, "body": True}
SECONDS = 3.9

FRAMES = film("""
........ ........ .ll..mm. .ll..mm. .ll..mm. .l....m. ........
........ ..l.m... llllmmmm llllmmmm llllmmmm l..l..m. ..l..m..
..l.m... .llmmm.. lllwwmmd lllwwmmd lllmmmmd ...w.... ........
..lmm... .lmwmd.. llwwwwmd llwwwwmd lllwwmmd l.w..w.d .l.w..d.
...m.... ..mmd... .lmwwmd. .lmwwmd. .lmmmmd. ........ ........
........ ...d.... ..mmmd.. ..mmmd.. ..mmmd.. ..m..d.. ...m....
........ ........ ...dd... ...dd... ...dd... ...d.... ........
........ ........ ........ ........ ........ ........ ........
""")


def texture():
    return paint(FRAMES, {"w": "ffffff", "l": "ff6a5c", "m": "f82423", "d": "9c0f1c"})


PARTICLE = effect("effect_instant_health", FRAMES, drift("outwards", "Math.random(1.5, 2.5)", acceleration=(0, 0.2, 0),
                                                         drag=4, half=(0.25, 0.5, 0.25)),
                  size=0.16, lifetime="Math.random(0.7, 1.1)", burst=9)
