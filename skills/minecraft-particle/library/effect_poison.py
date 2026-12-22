"""Poison: toxic green bubbles that swell until a skull shows, then pop."""
from status import PREVIEW, SECONDS, drift, effect, film, paint

FRAMES = film("""
........ ........ ..dddd.. ..dddd.. ..dddd.. ..l..g.. ........
........ ...dd... .dhlggd. .dhlggd. .dhlggd. .l....m. ......g.
...dd... ..dhgd.. dhlggggd dhlggggd dhlggggd ........ ........
..dhgd.. .dhlggd. dlgggggd dkkggkkd dkkggkkd g......m ........
..dgmd.. .dlggmd. dggggggd dkkggkkd dkkggkkd ........ l.......
...dd... ..dgmd.. dgggggmd dgggggmd dgggggmd g......m ........
........ ...dd... .dggmmd. .dkgkgd. .dkgkgd. .m....m. ......m.
........ ........ ..dddd.. ..dddd.. ..dddd.. ...m.m.. ........
""")


def texture():
    return paint(FRAMES, {"h": "eaffb0", "l": "a8ee5c", "g": "70d23c", "m": "48a424", "d": "2c6c18", "k": "1c4410"})


PARTICLE = effect("effect_poison", FRAMES, drift([0, 1, 0], "Math.random(0.3, 0.7)", center=0.7), size=0.13,
                  lifetime="Math.random(0.9, 1.4)", rate=7)
