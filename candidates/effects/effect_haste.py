"""Haste: small gold pickaxes that swing fast."""
from status import PREVIEW, SECONDS, effect, film, hover, paint

FRAMES = film("""
........ ..wll... ..lwl... ..lll... ..lll... ..l.....
...ll... ....llm. ....wlm. ....lwm. ....llm. ......m.
.....m.. .....bm. .....bm. .....bm. .....bm. ........
....bm.. ....b.mm ....b.mm ....b.wm ....b.mm ....b...
...b.... ...b...d ...b...d ...b...d ...b...w .......d
..b..... ..b....d ..b....d ..b....d ..b....d ..b.....
........ .b...... .b...... .b...... .b...... ........
........ b....... b....... b....... b....... b.......
""")


def texture():
    return paint(FRAMES, {"w": "fffbd6", "l": "ffe25a", "m": "d9a520", "d": "94640f", "b": "8a5a2b"})


PARTICLE = effect("effect_haste", FRAMES, hover(rise=0.2, rotation="Math.sin(variable.particle_age * 1300) * 40"),
                  size=0.17, lifetime="Math.random(0.8, 1.1)")
