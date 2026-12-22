"""Guard break. An iron-bound oak shield cracks through the stud and bursts into splinters."""
from pixels import sprite, strip

TAGS = ["burst", "icon"]
PREVIEW = {"every": 1.78, "width": 3.6, "height": 3.4, "floor": 0}
SECONDS = 5.34

PALETTE = {
    "k": "29222b", "d": "454456", "s": "737689", "i": "afb5ba", "w": "e3ebdf",
    "b": "573426", "o": "845032", "r": "a26636", "l": "c68b4b",
    "g": "bb7628", "y": "f2bc49", "a": "fff1a4", "f": "fffbe8",
}
SHIELD = """
........kkkk........
.....kkkwwwwkkk.....
..kkkwwwiiiissikkk..
kkwwiisssdddsiiisskk
kwiwkddbbrrbbddkwisk
kissdbllorrobobdissk
kidsblrlorrobordbsdk
kidbblrlorrobrrdbsdk
kidsblorodkdorodbisk
kwissdddkgygkdddissk
kiskisskgayaygkskisk
ksdksidgyawiygddksdk
kiddsddkgiyygkddssdk
.kisblrokgygkrobsdk.
.kwdblorodkdorobsdk.
.kisblrrorrobrobsdk.
..kisdlorroobobsdk..
..kwikborrobbdksdk..
...kisdborbobdsdk...
....kiisdbobdsdk....
.....kwiisddsdk.....
......kkisddkk......
........kssk........
.........kk.........
""".split()
CUT = [12, 12, 11, 11, 10, 9, 9, 8, 9, 10, 10, 11, 10, 9, 10, 11, 11, 12, 11, 10, 10, 9, 10, 10]
BRANCH = {(8, 9), (7, 9), (6, 8), (5, 8), (4, 7), (11, 12), (12, 12), (13, 13), (14, 13), (15, 14)}


def texture():
    frames = []
    for phase in range(5):
        for right in (False, True):
            rows = []
            for y, line in enumerate(SHIELD):
                row = ""
                for x, c in enumerate(line):
                    seam = x == CUT[y] - 1
                    if (x >= CUT[y]) != right or c == ".":
                        c = "."
                    elif phase in (1, 2) and seam and abs(y - 11) <= (5 if phase == 1 else 12):
                        c = "k"
                    elif phase == 3 and (seam or (x, y) in BRANCH):
                        c = "f"
                    elif phase == 4 and (seam or (x, y) in BRANCH):
                        c = "d" if c in "isw" else "b"
                    row += c
                rows.append(row)
            frames.append(sprite(rows, PALETTE))
    for shard in (["...a...", "...f...", "..afa..", "afffffa", "..afa..", "...f...", "...a..."],
                  ["..wi", ".wis", "isd.", "dk.."], ["...l", "..lr", "..ro", ".ro.", ".ob.", "b..."],
                  [".ay", "yyg", ".go"]):
        piece = sprite(shard, PALETTE)
        frames.append({(x + 10 - len(shard[0]) // 2, y + 12 - len(shard) // 2): c for (x, y), c in piece.items()})
    return strip(frames, 20, 24)


UPDATE = (
    "v.birth = 1.60 - v.particle_lifetime;"
    "v.t = v.birth + v.particle_age;"
    "v.side = v.birth > 0.0501 ? 1 : -1;"
    "v.shard = v.birth > 0.1001;"
    "v.u = Math.clamp((v.t - 0.70) / 0.76, 0, 1);"
    "v.q = 1 - (1 - v.u) * (1 - v.u);"
    "v.a = v.particle_random_3 * 360;"
    "v.r = v.shard ? v.q * (0.5 + v.particle_random_4 * 0.98) : v.side * 0.78 * v.q;"
    "v.y = v.shard ? 1.22 + (0.25 + 5.2 * v.particle_random_2) * v.u * (1 - v.u) - v.u * (1 + v.particle_random_4 * 0.2) : 1.2 + 0.75 * v.u - 1.76 * v.u * v.u;"
    "v.s = v.shard ? (v.u > 0 ? 0.46 * (1 - v.u) : 0) : (0.81 - 0.055 * Math.sin(180 * Math.clamp((v.t - 0.45) * 6, 0, 1))) * Math.clamp(Math.min((v.t - 0.1) * 10, (1 - v.u) * 3), 0, 1);"
    "v.phase = v.t < 0.45 ? 0 : (v.t < 0.55 ? 1 : (v.t < 0.64 ? 2 : (v.t < 0.76 ? 3 : 4)));"
    "v.frame = v.shard ? (v.u < 0.12 ? 10 : (v.particle_random_4 > 0.78 ? 13 : (v.particle_random_4 > 0.4 ? 11 : 12))) : (v.side > 0 ? 1 : 0) + 2 * v.phase;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:guard_break",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/guard_break"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {"active_time": 0.47},
            "minecraft:emitter_rate_steady": {"spawn_rate": 90, "max_particles": 44},
            "minecraft:emitter_shape_point": {},
            "minecraft:particle_lifetime_expression": {"max_lifetime": "1.60 - v.emitter_age"},
            "minecraft:particle_initialization": {"per_update_expression": UPDATE},
            "minecraft:particle_motion_parametric": {
                "relative_position": ["v.shard ? v.r * Math.cos(v.a) : v.r", "v.y", "v.shard ? v.r * Math.sin(v.a) : 0"],
                "rotation": "v.shard ? v.a + 300 * v.u : -v.side * 56 * v.u",
            },
            "minecraft:particle_appearance_billboard": {
                "size": ["v.s * 20 / 24", "v.s"],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 20, "texture_height": 24 * 14,
                    "uv": [0, "24 * v.frame"], "uv_size": [20, 24],
                },
            },
        },
    },
}
