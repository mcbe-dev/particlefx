"""Resistance: violet shields that circle the body while a glint crosses them."""
from status import PREVIEW, SECONDS, effect, film, orbit, paint

FRAMES = film("""
........ ll.ll.mm ww.ll.mm ll.lw.mm ll.ll.mw ll.ll.mm l......m
..llmm.. lhhhmmmd wwhhmmmd lhhwwmmd lhhhmmww lhhhmmmd ...h....
..lhmd.. lhhhmmmd whhhmmmd lhwwmmmd lhhhmwwd lhhhmmmd ........
..lhmd.. lhhhmmmd lhhhmmmd lwwhmmmd lhhhwwmd lhhhmmmd l......d
...md... .lhhmmd. .lhhmmd. .whhmmd. .lhwwmd. .lhhmmd. ...h....
........ .lhhmmd. .lhhmmd. .lhhmmd. .lwwmmd. .lhhmmd. ........
........ ..lhmd.. ..lhmd.. ..lhmd.. ..whmd.. ..lhmd.. ..l..d..
........ ...md... ...md... ...md... ...md... ...md... ........
""")


def texture():
    return paint(FRAMES, {"w": "fbf4ff", "l": "d3a8ff", "h": "a868f5", "m": "8138dc", "d": "4a1a94"})


PARTICLE = effect("effect_resistance", FRAMES, orbit(0.7, 110, low=0.5, high=1.3), size=0.16,
                  lifetime="Math.random(1.3, 1.7)", rate=4)
