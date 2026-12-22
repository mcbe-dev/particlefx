"""Darkness: sculk souls whose dark shell pulses around a teal core, then swallows it."""
from status import PREVIEW, SECONDS, effect, film, hover, paint

FRAMES = film("""
........ ........ .m.kk... ........ .m.kkk.. ..kkkk.. ........
........ ..kkk... ..kkkkm. ..kkk... mkkkkkk. .kkkkkk. ..m.....
...kk... .kmmkk.. .kkmmkk. .kmmkk.. .kkmmkkm kkkkkkkk .....k..
..kkkk.. .kmccmk. kkmcwmkk .kmccmk. kkmccmkk kkkmmkkk ...kk...
..kkkk.. .kmccmk. kkmccmkk .kmccmk. kkmccmkk kkkkkkkk .k.kk...
...kk... ..kmmk.. .kkmmkk. ..kmmk.. .kkmmkk. kkkkkkkk .....m..
........ ...kk... m.kkkk.. ...kk... ..kkkkk. .kkkkkk. ..k.....
........ ........ ...kk.m. ........ .m.kk..m ..kkkk.. ........
""")


def texture():
    return paint(FRAMES, {"w": "d6fff8", "c": "29dfeb", "m": "0f6a78", "k": "0b1a24"})


PARTICLE = effect("effect_darkness", FRAMES, hover(rise=0.12), size=0.18, lifetime="Math.random(1.4, 1.8)", rate=4)
