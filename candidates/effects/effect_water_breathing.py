"""Water breathing: light blue bubbles that leave the mouth, grow, wobble up and pop."""
from status import PREVIEW, SECONDS, drift, effect, film, paint

FRAMES = film("""
........ ........ ........ ..llll.. ..llll.. l......m
........ ........ ..lll... .l....m. .l....m. ...l....
........ ...ll... .l...m.. l.ww...m l.ww...m .l....m.
...lm... ..lw.m.. .lw..m.. l.w....m l.w....m ........
...mm... ..l..m.. .l...m.. l......m l......m l......d
........ ...mm... ..mmm... l......d l......d ........
........ ........ ........ .m....d. .m....d. .m....d.
........ ........ ........ ..mmdd.. ..mmdd.. ....m...
""")


def texture():
    return paint(FRAMES, {"w": "ffffff", "l": "c4ecff", "m": "7cc6ea", "d": "4688b4"})


PARTICLE = effect("effect_water_breathing", FRAMES,
                  drift([0, 1, 0], "Math.random(0.3, 0.6)", center=1.1, half=(0.35, 0.2, 0.35),
                        acceleration=("Math.sin(variable.particle_age * 500) * 1.5", 0.2, 0)),
                  size=0.13, rate=8)
