"""Three fletched arrows peel away from the bow in rapid succession. Supply variable.yaw at the feet."""
from pixels import sprite, strip

TAGS = ["trail", "glow"]
TECHNIQUE = "path"
PREVIEW = {"every": 1.39, "width": 6.9, "height": 3.75, "floor": 0, "body": True}
SECONDS = 4.17
SIDE = 32
PALETTE = {"w": "fff5d9", "y": "edb34c", "o": "9d5430", "a": "99e8a8", "t": "3c9e79", "d": "324756"}

ARROW = """
.........................t......
....aatt.................wa.....
.....awwat...............wwad...
..tttttyyyyyyyyyyyyyyyyyywwwawd.
.....taatoooooooooooooooowwd....
....ttdd.................ad.....
.........................t......
""".split()


def texture():
    frames = [sprite([""]*13 + rows, PALETTE) for rows in (ARROW, [r[::-1] for r in ARROW])]
    frames.append(sprite([""]*15 + ["...............wa", "...............at"], PALETTE))
    return strip(frames, SIDE, SIDE)


UPDATE = (
    "v.birth = 1.27 - v.particle_lifetime;"
    "v.t = v.birth + v.particle_age;"
    "v.i = Math.max(0, Math.floor(v.birth * 30 - 0.001));"
    "v.a = 90 + (v.yaw ?? 0);"
    "v.main = v.i < 6;"
    "v.sign = 1 - 2*Math.mod(v.i,2);"
    "v.j = v.main ? Math.floor(v.i / 2) : Math.mod(v.i,3);"
    "v.angle = 14 * (v.j - 1);"
    "v.dir = v.a + v.angle;"
    "v.delay = v.main ? 0 : v.particle_random_1 * 0.18;"
    "v.u = Math.clamp((v.t - 0.21 - v.j*0.16 - v.delay) / 0.46, 0, 1);"
    "v.ray = v.particle_random_2 * 360;"
    "v.x = ((v.linked??0)?0:0.47) + ((v.linked??0)?v.distance*v.u:0.24+2.13*v.u) * Math.cos(v.angle);"
    "v.z = ((v.linked??0)?0:0.14) + ((v.linked??0)?v.distance*v.u:0.24+2.13*v.u) * Math.sin(v.angle);"
    "v.y = ((v.linked??0)?(v.dy+0.68)*v.u:1.36+0.46*v.u) - 0.68 * v.u * v.u + (v.main ? 0 : v.particle_random_3 * 0.2 - 0.15);"
    "v.s = (v.main ? 0.61 : (0.37 + 0.37 * v.particle_random_4)) * Math.clamp(Math.min(v.u*11, (1-v.u)*7),0,1);"
    "v.tile = v.main ? Math.mod(v.i,2) : 2;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:triple_shot",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/triple_shot"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {"active_time": 0.66},
            "minecraft:emitter_rate_steady": {"spawn_rate": 60, "max_particles": 41},
            "minecraft:emitter_shape_point": {},
            "minecraft:particle_lifetime_expression": {"max_lifetime": "1.27 - v.emitter_age"},
            "minecraft:particle_initialization": {"per_update_expression": UPDATE},
            "minecraft:particle_motion_parametric": {
                "relative_position": ["v.x * Math.cos(v.a) - v.z * Math.sin(v.a)", "v.y", "v.x * Math.sin(v.a) + v.z * Math.cos(v.a)"],
                "rotation": "v.main ? v.sign * (12 - 34*v.u + (v.slope??0)) : v.ray",
            },
            "minecraft:particle_appearance_billboard": {
                "size": ["v.s", "v.s"],
                "facing_camera_mode": "direction_z",
                "direction": {
                    "mode": "custom",
                    "custom_direction": ["v.main ? -v.sign*Math.sin(v.dir) : Math.cos(v.ray)", "v.main ? v.sign * 0.52 : 0.52", "v.main ? v.sign*Math.cos(v.dir) : Math.sin(v.ray)"],
                },
                "uv": {
                    "texture_width": SIDE, "texture_height": SIDE * 3,
                    "uv": [0, "32 * v.tile"], "uv_size": [SIDE, SIDE],
                },
            },
        },
    },
}
