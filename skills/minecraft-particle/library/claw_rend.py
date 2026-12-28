"""Right-handed claw sweep. Spawn at the wielder's feet with variable.yaw in Bedrock degrees."""
import math

from pixels import sprite, strip

TAGS = ["trail", "burst"]
PREVIEW = {"every": 1.08, "width": 4.4, "height": 3.65, "floor": 0, "body": True}
SECONDS = 3.24
SIDE = 40
PALETTE = {"w": "fff3cd", "p": "ffb086", "r": "f24a36", "c": "ac2336", "d": "5a1630"}


def texture():
    frames = []
    for tick in range(12):
        rows = [["."] * SIDE for _ in range(SIDE)]
        for lane in (-1, 0, 1):
            for j in range(32):
                x = 32 - j * 0.86 - 3 * math.sin(j * math.pi / 31) + lane * 5
                y = 4 + j + lane * 2
                head = tick * 8 - lane * 2
                tail = (tick - 5) * 5 - lane * 2
                if not tail <= j < head:
                    continue
                width = min(2.3, (head-j)*0.52, (j-tail)*0.45, 2.6*math.sin(math.pi*j/31))
                for u in range(max(0, int(x)-3), min(SIDE, int(x)+4)):
                    d = u - x
                    if abs(d) <= width:
                        rows[y][u] = ("w" if tick < 6 else "p") if abs(d) < 0.8 else "r" if d < 0 else "c" if d < 1.8 else "d"
        # Looking along +Z, right on the caster's screen corresponds to -X.
        frames.extend([sprite([row[::-1] for row in rows], PALETTE), sprite(rows, PALETTE)])
    frames.append(sprite([""]*18 + ["...................pw", "..................wpr", "..................rc"], PALETTE))
    return strip(frames, SIDE, SIDE)


UPDATE = (
    "v.birth = 0.96 - v.particle_lifetime;"
    "v.t = v.birth + v.particle_age;"
    "v.i = Math.max(0, Math.floor(v.birth * 30 - 0.001));"
    "v.slash = v.i < 2;"
    "v.sign = v.i == 0 ? 1 : -1;"
    "v.a = v.yaw ?? 0;"
    "v.swing = Math.clamp((v.t - 0.1) / 0.26, 0, 1);"
    "v.reach = 1 - (1 - v.swing) * (1 - v.swing);"
    "v.j = Math.clamp((v.birth - 0.067) / 0.27, 0, 1);"
    "v.u = Math.clamp((v.t - 0.14 - v.j * 0.23) / 0.42, 0, 1);"
    "v.side = -0.23 + 0.39 * v.swing;"
    "v.forward = 1.17 + 0.44 * v.reach;"
    "v.x = v.slash ? v.side : -0.87 + 1.84*v.j + 0.16*Math.sin(180*v.j) + v.u*(v.particle_random_2 - 0.23);"
    "v.y = v.slash ? 1.51 - 0.19*v.swing : Math.max(0.04, 2.17 - 1.58*v.j + v.u*(v.particle_random_3 - 0.25) - v.u*v.u);"
    "v.z = v.slash ? v.forward : 1.12 + 0.68*v.j + 0.78*v.u*v.particle_random_4;"
    "v.s = v.slash ? (v.t < 0.72 ? 0.96 : 0) : 0.81 * Math.sin(v.u * 180);"
    "v.x = v.x * .61;"
    "v.y = 1.68 + (v.y - 1.68) * .61;"
    "v.z = v.z * .61;"
    "v.s = v.s * .61;"
    "v.tile = v.slash ? 2 * Math.clamp(Math.floor((v.t - 0.075) * 18), 0, 11) + v.i : 24;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:claw_rend",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/claw_rend"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {"active_time": 0.34},
            "minecraft:emitter_rate_steady": {"spawn_rate": 60, "max_particles": 22},
            "minecraft:emitter_shape_point": {},
            "minecraft:particle_lifetime_expression": {"max_lifetime": "0.96 - v.emitter_age"},
            "minecraft:particle_initialization": {"per_update_expression": UPDATE},
            "minecraft:particle_motion_parametric": {
                "relative_position": ["v.x*Math.cos(v.a) - v.z*Math.sin(v.a)", "v.y", "v.x*Math.sin(v.a) + v.z*Math.cos(v.a)"],
                "rotation": "v.slash ? 0 : 240 * v.u",
            },
            "minecraft:particle_appearance_billboard": {
                "size": ["v.s", "v.s"],
                "facing_camera_mode": "direction_z",
                "direction": {
                    "mode": "custom",
                    "custom_direction": ["v.slash ? -v.sign * Math.sin(v.a) : Math.cos(360*v.j + v.a)", "v.slash ? 0.26 * v.sign : 0.55", "v.slash ? v.sign * Math.cos(v.a) : Math.sin(360*v.j + v.a)"],
                },
                "uv": {
                    "texture_width": SIDE, "texture_height": SIDE * 25,
                    "uv": [0, "40 * v.tile"], "uv_size": [SIDE, SIDE],
                },
            },
        },
    },
}
