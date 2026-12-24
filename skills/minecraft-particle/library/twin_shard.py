"""Twin diamond bolts fly directly from the shoulders into one piercing hit. Spawn at the feet and set variable.yaw."""
from volley import PREVIEW, atlas, attack

TECHNIQUE = "converge"
TAGS = ["trail", "magic", "burst"]
SECONDS = 3.6


def texture():
    return atlas([
        ".....w.....",
        "....bwb....",
        "....bwb....",
        "...bwwba...",
        "..abwwbca..",
        ".dcbwwbcad.",
        "..acwbca...",
        "...cbca....",
        "....ba.....",
        ".....d.....",
    ], ('f4ffff', '162748', '22619b', '60e8ff', '479ecf'))


PARTICLE = attack("twin_shard", spread=1.05, rise="0.10*Math.sin(180*v.u)", lateral="1-v.u", turn="v.hand*22", flight=0.49, trail=0.16)
