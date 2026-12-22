"""Hero of the village: emeralds on a red ribbon tossed up like medals."""
from status import PREVIEW, SECONDS, drift, effect, film, paint

FRAMES = film("""
.......... ....gg.... ....gg.... ....ww.... ....gg.... .....g....
....gg.... ...wlgd... ...wlgd... ...wwwg... ...wlgd... ..........
...wlgd... ..wlggmd.. ..wlgwmd.. ..wwwggd.. ..wlggmd.. ..w....d..
...wlgd... ..wlggmd.. ..wlwwmd.. ..wwggmd.. ..wlggmd.. ..........
...wlgd... ..wlggmd.. ..wwwgmd.. ..wlggmd.. ..wlggmd.. ....l.....
....gd.... ..wlggmd.. ..wwggmd.. ..wlggmd.. ..wlggmd.. ..........
.......... rr.lgmd.rr rr.lgmd.rr rr.lgmd.rr rr.lgmd.rr r...m....r
...rrrr... rsr.gd.rsr rsr.gd.rsr rsr.gd.rsr rsr.gd.rsr ..........
..s....s.. .srrrrrrs. .srrrrrrs. .srrrrrrs. .srrrrrrs. ..s..r.s..
.......... ..ssrrss.. ..ssrrss.. ..ssrrss.. ..ssrrss.. ..........
""")


def texture():
    return paint(FRAMES, {"w": "e6ffe8", "l": "7cf79a", "g": "22d45c", "m": "129c42", "d": "07662c", "r": "e8241c", "s": "9c0e10"})


PARTICLE = effect("effect_village_hero", FRAMES,
                  drift([0, 1, 0], "Math.random(2.4, 3.4)", acceleration=("(variable.particle_random_2 - 0.5) * 2", -3.6, 0),
                        drag=0.6, center=0.6, half=(0.4, 0.2, 0.4)),
                  size=0.17, lifetime="Math.random(1, 1.3)", rate=5)
