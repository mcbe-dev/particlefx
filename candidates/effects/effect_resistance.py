"""Resistance: slate shields scarred by a sword that circle the body and catch the light."""
from status import PREVIEW, SECONDS, effect, film, orbit, paint

FRAMES = film("""
.......... .nn.nn.nn. .nn.nn.nn. .nn.nn.nn. .nn.nn.nn. .n..n...n.
..nn..nn.. nllllllmmn nwwlllmmmn nlllwwllmn nllllllmwn ..........
..nllmmn.. nlmmmmddmn nwmmmmddmn nlmwwmddmn nlmmmmdwwn n...m....n
..nlmdmn.. nlmmmddmmn nlmmmddmmn nlwwmddmmn nlmmmdwwmn ..........
..nldmmn.. nldmddmmmn nldmddmmmn nwwmddmmmn nldmdwwmmn n..d..m..n
...nmmn... nlmddmmmdn nlmddmmmdn nwmddmmmdn nlmdwwmmdn ..........
....nn.... .nldmdmdn. .nldmdmdn. .nldmdmdn. .nlwwdmdn. .n......n.
.......... .nlmmmmdn. .nlmmmmdn. .nlmmmmdn. .nwwmmmdn. ....m.....
.......... ..nlmmdn.. ..nlmmdn.. ..nlmmdn.. ..nwmmdn.. ..n....n..
.......... ....nn.... ....nn.... ....nn.... ....nn.... ....n.....
""")


def texture():
    return paint(FRAMES, {"w": "f4f6ff", "l": "b2b8ce", "m": "868da8", "d": "525a78", "n": "363c58"})


PARTICLE = effect("effect_resistance", FRAMES, orbit(0.7, 110, low=0.5, high=1.3), size=0.18,
                  lifetime="Math.random(1.3, 1.7)", rate=4)
