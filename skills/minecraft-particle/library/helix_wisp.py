"""Violet and lilac wisps spiral along opposite sides of the aim line before collapsing into a star. Spawn at the feet and set variable.yaw."""
from volley import PREVIEW, atlas, attack

TECHNIQUE = "converge"
TAGS = ["trail", "magic", "burst"]
SECONDS = 3.6


def texture():
    return atlas([
        "....b....",
        "....w....",
        "...bwb...",
        "..bcwcb..",
        "bwwwwwbwb",
        "..bcwcb..",
        "...bwb...",
        "....w....",
        "....b....",
    ], ('fff3ff', '352461', '713fc0', 'e3abff', 'b365fc'))


PARTICLE = attack("helix_wisp", spread=0.96, rise="v.hand*0.78*Math.sin(510*v.u)*(1-v.u*v.u)", lateral="Math.cos(510*v.u)*(1-v.u*v.u)", turn="v.hand*285*v.u", flight=0.95, trail=0.19)
