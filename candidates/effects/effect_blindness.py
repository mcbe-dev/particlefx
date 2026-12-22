"""Blindness: white eyes that open, get struck out by a red slash and drain to grey."""
from status import PREVIEW, SECONDS, effect, film, orbit, paint

FRAMES = film("""
............ ............ .rs......... .rs......... .rs......... .rs......... .r..........
............ ...kkkkkk... ..rskkkkk... ..rskkkkk... ..rskkkkk... ..rs........ ............
............ .kkwwwwwwkk. .kkrswwwwkk. .kkrswwwwkk. .kkrsgggdkk. ...rs....... ...s....k...
..kkkkkkkk.. kwwwiiiiwwwk kwwwrsiiwwwk kwwwrsiiwwwk kgggrsddgggk .kkkrskkkkk. .k..........
.kwwippiwwk. kwwiippiiwwk kwwiirpiiwwk kwwiirsiiwwk kggddrsddggk kkgddrsddgkk .....r...d..
.kwwippiwwk. kwwiippiiwwk kwwiippiiwwk kwwiiprsiwwk kggddkrsdggk k.kkkkrskk.k k...........
..kkkkkkkk.. kwwwiiiiwwwk kwwwiiiiwwwk kwwwiiirswwk kgggdddrsggk .......rs... .......s....
............ .kkwwwwwwkk. .kkwwwwwwkk. .kkwwwwwrsk. .kkggggdrsk. ........rs.. ...k......k.
............ ...kkkkkk... ...kkkkkk... ...kkkkkkrs. ...kkkkkkrs. .........rs. ............
............ ............ ............ ..........rs ..........rs ..........rs ...........r
""")


def texture():
    return paint(FRAMES, {"w": "f4faf8", "i": "8fb8b2", "p": "10181c", "k": "22343a", "g": "8c9696", "d": "5a6668",
                          "r": "ff2a1c", "s": "b00c12"})


PARTICLE = effect("effect_blindness", FRAMES, orbit(0.5, 60, low=1.2, high=1.8), size=0.2,
                  lifetime="Math.random(1.4, 1.8)", rate=3)
