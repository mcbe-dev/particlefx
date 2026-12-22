"""Fire resistance: wine red shields with a flame held inside that flickers and goes out."""
from status import PREVIEW, SECONDS, effect, film, orbit, paint

FRAMES = film("""
.......... .nn.nn.nn. .nn.nn.nn. .nn.nn.nn. .nn.nn.nn. .nn.nn.nn. .n..n...n.
..nn..nn.. nlllolllmn nllllollmn nlllolllmn nllllllmmn nllllllmmn ..........
..nllmmn.. nlmmoommmn nlmmoommmn nlmmoommmn nlmmmmmmmn nlmmsmmmmn n...s....n
..nlommn.. nlmoyommmn nlmmoyommn nlmoyommmn nlmmommmmn nlmmmsmmmn .....s....
..nloymn.. nloyyyomdn nlmoyyyodn nloyyyomdn nlmoyommdn nlmmsmmmdn n..m......
...noon... nloywyyodn nloyywyodn nloywyyodn nlmoyyomdn nlmmmmmmdn ........n.
....nn.... .nloywyon. .nloywyon. .nloywyon. .nlmoomdn. .nlmmmmdn. .n...d....
.......... .nlmoomdn. .nlmoomdn. .nlmoomdn. .nlmmmmdn. .nlmmmmdn. ..........
.......... ..nlmmdn.. ..nlmmdn.. ..nlmmdn.. ..nlmmdn.. ..nlmmdn.. ..n....n..
.......... ....nn.... ....nn.... ....nn.... ....nn.... ....nn.... ....n.....
""")


def texture():
    return paint(FRAMES, {"l": "b48f94", "m": "7d5660", "d": "5a3844", "n": "3e2230", "o": "ff8a14", "y": "ffd83c",
                          "w": "fffbd0", "s": "c8c0bc"})


PARTICLE = effect("effect_fire_resistance", FRAMES, orbit(0.7, 110, low=0.5, high=1.3), size=0.18,
                  lifetime="Math.random(1.3, 1.7)", rate=4)
