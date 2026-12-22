"""Health boost: empty heart containers that fill up from the bottom and shine."""
from status import PREVIEW, SECONDS, drift, effect, film, paint

FRAMES = film("""
.kk..kk. .kk..kk. .kk..kk. .kk..kk. .kk..kk. .ww..ww. .k....k.
k..kk..k k..kk..k k..kk..k kllkkmmk kwlkkmmk wwwwwwww ...k....
k......k k......k k......k klllmmmk kwllmmmk wwwwwwww k......k
k......k k......k klllmmmk klllmmmk klllmmmk wwwwwwww ........
.k....k. .kllmmk. .kllmmk. .kllmmk. .kllmmk. .wwwwww. .k....k.
..k..k.. ..kmdk.. ..kmdk.. ..kmdk.. ..kmdk.. ..wwww.. ........
...kk... ...kk... ...kk... ...kk... ...kk... ...ww... ...k....
........ ........ ........ ........ ........ ........ ........
""")


def texture():
    return paint(FRAMES, {"w": "fff4d6", "l": "ffa64a", "m": "f0641e", "d": "b03a10", "k": "4a1a10"})


PARTICLE = effect("effect_health_boost", FRAMES, drift([0, 1, 0], "Math.random(0.15, 0.3)"), size=0.17,
                  lifetime="Math.random(1.2, 1.6)", rate=4)
