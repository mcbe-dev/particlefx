"""Bad omen: small raider banners with a scowling face that flutter and tear."""
from status import PREVIEW, SECONDS, drift, effect, film, paint

FRAMES = film("""
bbbbbbb. bbbbbbb. bbbbbbb. bbbbbbb. bbbbbbb. bb...bb.
.gggggm. .gggggm. .gggggm. .gggggm. .gggggm. .g...m..
.kgggkm. .kgggkm. .kgggkm. .kgggkm. .kgggkm. .k...k..
.gkgkgm. .gkgkgm. .gkgkgm. .gkgkgm. .gkgkgm. ........
.ggggmm. .ggggmm. .ggggmm. .ggggmm. .g.ggm.. .g......
.gkkkgm. ..gkkkgm .gkkkgm. gkkkgm.. .g.kkm.. ....k...
.ggggmm. ..ggggmm .ggggmm. ggggmm.. ..g..m.. ........
.g.gg.m. ..g.gg.m .g.gg.m. g.gg.m.. .g...... ..g..m..
""")


def texture():
    return paint(FRAMES, {"b": "7a5a34", "g": "2f9a63", "m": "0f6b40", "k": "06251a"})


PARTICLE = effect("effect_bad_omen", FRAMES, drift([0, 1, 0], "Math.random(0.2, 0.35)"), size=0.16,
                  lifetime="Math.random(1.2, 1.6)", rate=4)
