"""Instant damage: dark red slashes that cut across the body and split apart."""
from status import effect, film, hover, paint

PREVIEW = {"every": 1.3, "width": 2.2, "height": 2.6, "floor": 0.05, "body": True}
SECONDS = 3.9

FRAMES = film("""
........ .......w .......w .......l .......m ........
.......w ......ww ......wl ......lm ......m. .......d
......w. .....ww. .....wlm .....lmd ........ ........
........ ....ww.. ....wlm. ....lmd. ....md.. .....d..
........ ...w.... ..wwlm.. ..llmd.. ...md... ........
........ ........ .wwlm... .llmd... ........ ..d.....
........ ........ .wlm.... .lmd.... .md..... ........
........ ........ wm...... lm...... m....... d.......
""")


def texture():
    return paint(FRAMES, {"w": "ffe9e4", "l": "e8707c", "m": "a32a3e", "d": "4f1226"})


PARTICLE = effect("effect_instant_damage", FRAMES, hover(rotation="variable.particle_random_1 * 70 - 35"),
                  size=0.16, lifetime="Math.random(0.3, 0.45)", rate=12, active=0.6)
