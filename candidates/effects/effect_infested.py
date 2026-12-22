"""Infested: grey silverfish that hop off the body and whip their tails as they crawl."""
from status import PREVIEW, SECONDS, drift, effect, film, paint

FRAMES = film("""
............ ............ ..........dd ............ ..........dd ............ ............
............ ....llm..... ..ll.....dm. ....llm..... ..ll.....dm. ....llm..... ............
....ll...... ..llwmlmm... .lwmlm...md. ..llwmlmm... .lwmlm...md. ..llwmlmm... ....l.......
...lwmlm.... .lwmlmmdmm.. lwmlmmdmmdm. .lwmlmmdmm.. lwmlmmdmmdm. .lwmlmmdmm.. .......m....
..kwmlmdmm.. kwmmlmdmdmdd kwmmlmdmdmd. kwmmlmdmdmdd kwmmlmdmdmd. kwmmlmdmdmdd .w..........
..kkmdmdd.d. kkmdmddmdd.d kkmdmddmdd.. kkmdmddmdd.d kkmdmddmdd.. kkmdmddmdd.d .....d...d..
...k.k.k.... .k.k.k.k.... ..k.k.k.k... .k.k.k.k.... ..k.k.k.k... .k.k.k.k.... ............
""")


def texture():
    return paint(FRAMES, {"w": "f4f4f0", "l": "bcc0be", "m": "8c9290", "d": "5a605e", "k": "141618"})


MOTION = drift("outwards", "Math.random(0.8, 1.4)", acceleration=(0, -4, 0), center=0.9, half=(0.3, 0.4, 0.3))
MOTION["minecraft:particle_motion_collision"] = {"collision_radius": 0.12, "coefficient_of_restitution": 0.35}
PARTICLE = effect("effect_infested", FRAMES, MOTION, size=0.22, rate=5, lit=True)
