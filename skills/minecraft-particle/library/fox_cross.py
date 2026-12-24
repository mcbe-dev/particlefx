"""A pair of fox flames weave across each other and close on the mark. Spawn at the feet and set variable.yaw."""
from volley import PREVIEW, atlas, attack

TECHNIQUE = "converge"
TAGS = ["trail", "magic", "burst"]
SECONDS = 3.6


def texture():
    return atlas([
        "......c..",
        "..c..cb..",
        "..bcccb..",
        "..bbcbba.",
        ".abbbwbca",
        "acbwwwbca",
        "acbwwwbca",
        ".acbbcbad",
        "..aadad..",
    ], ('fff7dc', '59203d', 'bf2945', 'ffb349', 'ff6032'))


PARTICLE = attack("fox_cross", spread=1.04, rise="0.38*v.hand*Math.sin(180*v.u)", lateral="Math.cos(220*v.u)*(1-v.u*v.u)", turn="v.hand*32*Math.cos(360*v.u)", flight=0.72, trail=0.25)
