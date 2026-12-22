"""Absorption: golden hearts edged in blue that circle the body like a guard."""
from status import PREVIEW, SECONDS, effect, film, orbit, paint

FRAMES = film("""
........ .ll..ll. .ll..ll. .ll..lw. .ll..ll. .b....b.
..l..l.. lwlllmmb lllwlmmb llllwwmb llllmmmb ........
.lwlmmb. lwllmmmb llwwmmmb lllwwmmb llllmmmb b..l...b
.llmmmb. llllmmmb lwwlmmmb llwwmmmb llllmmmb ........
..mmmb.. .lmmmmb. .lmmmmb. .wmmmmb. .lmmmmb. .b....b.
...bb... ..mmmb.. ..mmmb.. ..mmmb.. ..mmmb.. ........
........ ...bb... ...bb... ...bb... ...bb... ...b....
........ ........ ........ ........ ........ ........
""")


def texture():
    return paint(FRAMES, {"w": "fffde0", "l": "ffd94a", "m": "eda31c", "b": "2f62c4"})


PARTICLE = effect("effect_absorption", FRAMES, orbit(0.7, 140, low=0.6, high=1.3), size=0.16,
                  lifetime="Math.random(1.2, 1.6)", rate=4)
