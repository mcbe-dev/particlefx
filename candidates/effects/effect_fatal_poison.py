"""Fatal poison: toxic green skulls that melt from the jaw down."""
from status import PREVIEW, SECONDS, drift, effect, film, paint

FRAMES = film("""
........ .hllll.. .hllll.. .hllll.. ........ ........
..hll... hlllllm. hlllllm. hlllllm. ..lll... ........
.hlllm.. hkklkkm. hkklkkm. hkklkkm. .hllllm. ..l.l...
.kklkk.. lkklkkm. lkklkkm. lkklkkm. hkklkkm. ........
.llkmm.. .llkmmd. .llkmmd. .llkmmd. lkklkkm. .lm.mm..
..lmm... ..lmmm.. ..lmmm.. ..l.mm.. .l.kmmd. .l.m.d..
........ ..l.m.d. ..l.m.d. .l..m.d. .l..m.d. ....m...
........ ........ ......d. .l....d. ....m.d. .l....d.
""")


def texture():
    return paint(FRAMES, {"h": "dcffb4", "l": "8ed65a", "m": "4e9331", "d": "2a5c1c", "k": "10260c"})


PARTICLE = effect("effect_fatal_poison", FRAMES, drift([0, 1, 0], "Math.random(0.2, 0.4)"), size=0.16, rate=5)
