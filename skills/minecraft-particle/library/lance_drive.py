"""Lance thrust. Spawn at the wielder feet and set variable.yaw in Bedrock degrees."""
from pixels import sprite, strip

TAGS = ["trail", "glow"]
PREVIEW = {"every": 1.1, "width": 5.7, "height": 3.35, "floor": 0, "body": True, "variables": {"yaw": -65}}
SECONDS = 3.3
SIDE = 40
PALETTE = {"w": "f9ffff", "a": "91f9ef", "t": "38bfc7", "b": "3461a0"}

def texture():
    frames = []
    for thick in (1, 2):
        rows = [["."]*SIDE for _ in range(SIDE)]
        for x in range(2, 39):
            radius = min(thick, (x+4)//7) if x < 26 else min(6, 39-x)
            for d in range(-radius, radius+1):
                if x < 26 and d and x < 14:
                    continue
                if x >= 26 and abs(d) >= 2 and x + abs(d) < 32:
                    continue
                rows[20+d][x] = "w" if d == 0 or x > 32 and abs(d) < 2 else "a" if abs(d)<3 else "t" if d < 0 else "b"
            if 9 < x < 24:
                rows[16][x] = "t"
            if 4 < x < 18:
                rows[24][x] = "a"
        frames.extend([sprite(rows, PALETTE), sprite([r[::-1] for r in rows], PALETTE)])
    for art in ([".aa", "awa", "at."], ["....w", "...awa", "..awwwa", "...awa", "....w"]):
        frames.append(sprite([""]*18 + ["."*16+r for r in art], PALETTE))
    return strip(frames, SIDE, SIDE)


UPDATE = (
    "v.birth = 0.98 - v.particle_lifetime;"
    "v.t = v.birth + v.particle_age;"
    "v.i = Math.max(0, Math.floor(v.birth * 30 - 0.001));"
    "v.a = 90 + (v.yaw ?? 0);"
    "v.main = v.i < 2;"
    "v.sign = 1 - 2 * v.i;"
    "v.dir = v.a;"
    "v.ray = 360 * v.particle_random_1;"
    "v.t1 = Math.clamp((v.t - 0.10) / 0.23, 0, 1);"
    "v.u = Math.clamp((v.t - 0.32 - 0.1 * v.particle_random_2) / 0.48, 0, 1);"
    "v.reach = 1 - (1-v.t1)*(1-v.t1);"
    "v.span = 0.98 * v.reach * Math.clamp((0.53 - v.t)*5, 0, 1);"
    "v.x = v.main ? 0.39 + 1.94 * v.reach - v.span : 2.24 - v.u * v.particle_random_4;"
    "v.z = 0.31 + (v.main ? 0 : v.u * 0.68 * Math.cos(v.ray));"
    "v.y = 1.21 + (v.main ? 0 : v.u * 0.72 * Math.sin(v.ray) - 0.39 * v.u * v.u);"
    "v.s = v.main ? v.span : 0.76 * Math.sin(180 * v.u);"
    "v.tile = v.main ? v.i + (v.t > 0.24 ? 2 : 0) : (v.particle_random_2 < 0.25 ? 5 : 4);"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:lance_drive",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/lance_drive"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {"active_time": 0.41},
            "minecraft:emitter_rate_steady": {"spawn_rate": 60, "max_particles": 26},
            "minecraft:emitter_shape_point": {},
            "minecraft:particle_lifetime_expression": {"max_lifetime": "0.98 - v.emitter_age"},
            "minecraft:particle_initialization": {"per_update_expression": UPDATE},
            "minecraft:particle_motion_parametric": {
                "relative_position": ["v.x * Math.cos(v.a) - v.z * Math.sin(v.a)", "v.y", "v.x * Math.sin(v.a) + v.z * Math.cos(v.a)"],
                "rotation": "v.main ? 0 : v.ray",
            },
            "minecraft:particle_appearance_billboard": {
                "size": ["v.s", "v.s"],
                "facing_camera_mode": "direction_z",
                "direction": {
                    "mode": "custom",
                    "custom_direction": ["v.main ? -v.sign*Math.sin(v.dir) : Math.cos(v.ray)", "v.main ? v.sign * -0.66 : 0.56", "v.main ? v.sign*Math.cos(v.dir) : Math.sin(v.ray)"],
                },
                "uv": {
                    "texture_width": SIDE, "texture_height": SIDE * 6,
                    "uv": [0, "40 * v.tile"], "uv_size": [SIDE, SIDE],
                },
            },
        },
    },
}
