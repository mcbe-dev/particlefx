"""Simple luck: a green four leaf clover."""
from status import PREVIEW, SECONDS, bloom, paint, simple

FRAMES = bloom("""
.gg.gg.
ghg.ghg
gggdggg
..ddd..
gggdggg
ggg.ggg
.gg.gg.
""")


def texture():
    return paint(FRAMES, {"g": "3cc84c", "h": "a4f49c", "d": "1c7c34"})


PARTICLE = simple("simple_luck", FRAMES)
