"""Levitation: pale rings that lift from the feet to over the head."""
from status import PREVIEW, SECONDS, drift, effect, film, paint

FRAMES = film("""
................ ................ .....wwwlll..... .....wwwlll..... .....w..lll..... ................
................ .....wwlll...... ..www......llm.. ..www......llm.. ..w.w......l.m.. .....w....l.....
......wllm...... ...ww.....lm.... .w............m. .w............m. .w............m. ..w..........m..
....w......m.... ..w.........m... w..............d w..............d w..............d ................
......lmmd...... ...ll.....dd.... .l............d. .l............d. ..............d. .l............d.
................ .....lmmmd...... ..llm......ddd.. ..llm......ddd.. ..l.m......d.... ....m......d....
................ ................ .....mmmddd..... .....mmmddd..... .....m..dd...... ................
................ ................ ................ ................ ................ ................
""")


def texture():
    return paint(FRAMES, {"w": "ffffff", "l": "ceffff", "m": "a8c8f0", "d": "8a7fd0"})


PARTICLE = effect("effect_levitation_rings", FRAMES,
                  drift([0, 1, 0], 1.1, center=0.1, half=(0, 0, 0)), size=0.6, lifetime=1.7, rate=2.2, active=1.4)
