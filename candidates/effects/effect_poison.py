"""Poison: green drops that swell on the skin, let go and splash."""
from status import PREVIEW, SECONDS, drift, effect, film, paint

FRAMES = film("""
........ ........ ...l.... ...l.... ...l.... ........ ........
........ ...l.... ...l.... ...lm... ...lm... ........ ........
........ ...lm... ..llm... ..llm... ..llm... ........ ........
...l.... ..lmm... ..lhmm.. .lhmmm.. .lhmmm.. ........ .l...m..
...mm... ..lmmd.. .lhmmd.. .lhmmmd. .lhmmmd. .l.l.m.. ........
........ ...dd... .lmmmd.. .lmmmmd. .lmmmmd. ..lhmm.. ........
........ ........ ..mdd... ..mmdd.. ..mmdd.. .lhmmmd. ..m.d...
........ ........ ........ ........ ........ lmmmmddd .m...dd.
""")


def texture():
    return paint(FRAMES, {"h": "e4ffb0", "l": "aed65c", "m": "78a83c", "d": "44701f"})


PARTICLE = effect("effect_poison", FRAMES, drift([0, -1, 0], 0, acceleration=(0, -1.6, 0), center=1.2,
                                                 half=(0.5, 0.5, 0.5)),
                  size=0.13, lifetime="Math.random(0.8, 1.1)", rate=8)
