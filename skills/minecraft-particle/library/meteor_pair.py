"""Two staggered molten rocks arc above the target and strike in succession. Spawn at the feet and set variable.yaw."""
from volley import PREVIEW, atlas, attack

TECHNIQUE = "converge"
TAGS = ["trail", "magic", "burst"]
SECONDS = 3.6


def texture():
    return atlas([
        "...ddddd...",
        "..daccbad..",
        ".dacbbbaad.",
        ".dbbwwbcad.",
        ".dabwcabbd.",
        ".dcaaccbad.",
        "..dbbcadd..",
        "...dddd....",
    ], ('fff6b0', '401d2a', '933436', 'ffb32d', 'ec5a23'))


PARTICLE = attack("meteor_pair", spread=1.15, rise="1.55*Math.sin(180*v.u)", lateral="(1-v.u)*(1+0.42*Math.sin(180*v.u))", turn="v.hand*360*v.u", flight=0.84, delay=0.18, trail=0.28)
