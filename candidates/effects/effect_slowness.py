"""Slowness: heavy blue-grey arrows that sink to the feet."""
from status import PREVIEW, SECONDS, drift, effect, film, paint

FRAMES = film("""
........ ........ ll....mm ll....mm ........ ........
........ ll....mm lhl..mmd lhl..mmd ll....md ........
........ lhl..mmd .lhlmmd. .lhlmmd. .hl..md. .l....d.
.l....d. .lhlmmd. l.lhmd.d ..lhmd.. ..l.md.. ........
..l..d.. ..lhmd.. lhl..mmd l......d ........ ..l..d..
...md... ...md... .lhlmmd. .hl..md. .l....d. ........
........ ........ ..lhmd.. ..lhmd.. ..l.md.. ...m....
........ ........ ...md... ...md... ...m.... ........
""")


def texture():
    return paint(FRAMES, {"h": "d9e8ff", "l": "a3c2ee", "m": "7295c9", "d": "435f8f"})


PARTICLE = effect("effect_slowness", FRAMES, drift([0, -1, 0], "Math.random(0.3, 0.5)", center=1.2, half=(0.6, 0.6, 0.6)),
                  lifetime="Math.random(1.3, 1.8)", rate=5)
