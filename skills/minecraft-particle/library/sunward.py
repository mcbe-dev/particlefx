"""Sunward: six gilded shields rise into formation, intercept a hit and fly outwards."""
from pixels import sprite, strip

PREVIEW = {"every": 3.4, "width": 2.8, "height": 2.8, "floor": 0.0, "body": True}
SECONDS = 6.8
SLOTS, RATE = 24, 24

SHIELD = """
.......ww.......
......wyyw......
....wwyppyww....
..wwyyppppyyww..
wwyypddbbddpyyww
lypdddbccbdddpyl
lypddbcwwcbddpyl
lypdbcwyywcbdpyl
lypbcwyyyywcbpyl
lypdbcwyywcbdpyl
.lypdbcwwcbdpyl.
.lypddbccbddpyl.
..lypddbbddpyl..
..lyypddddpyyl..
...lyypddpyyl...
....lyyppyyl....
.....lyyyyl.....
......lyyl......
.......ll.......
""".replace(" ", "").split()
PALETTE = {"w": "fffbd4", "y": "ffcd51", "l": "b56328", "p": "6a3928",
           "d": "1c2757", "b": "197dbe", "c": "68ecff"}
WIDTH, HEIGHT = 16, 19
FRAMES = [SHIELD, [row.translate(str.maketrans("dpbcy", "bcwww")) for row in SHIELD]]
FRAMES.append(["....lywwwwyyl..." if y < 16 else "......lyyl......" for y in range(HEIGHT)])


def texture():
    return strip([sprite(rows, PALETTE) for rows in FRAMES], WIDTH, HEIGHT)


# Recover a shared clock and a stable slot from each particle's birth time.
UPDATE = (
    "v.birth = 3.2 - v.particle_lifetime;"
    "v.clock = v.birth + v.particle_age;"
    f"v.slot = Math.clamp(Math.floor(v.birth * {RATE} - 0.001), 0, {SLOTS - 1});"
    "v.i = Math.mod(Math.floor(v.slot / 2), 6);"
    "v.edge = v.slot >= 12;"
    "v.grow = Math.sin(90 * Math.clamp((v.clock - v.i / 12) * 3, 0, 1));"
    "v.hit = Math.max(0, 1 - 6 * Math.abs(v.clock - 1.42 - v.i * 0.1));"
    "v.exit = Math.clamp((v.clock - 2.53 - 0.035 * v.i) * 2.3, 0, 1);"
    "v.angle = v.i * 60 + v.emitter_random_1 * 60 + v.clock * 94 + 52 * v.exit;"
    "v.cut = v.angle + (v.edge ? 90 : 0);"
    "v.tilt = 0.31 + 0.33 * v.hit - v.exit * 1.4;"
    "v.radius = 0.76 - 0.13 * v.hit + 0.48 * v.exit;"
    "v.scale = v.grow * (1 + 0.16 * v.hit) * (1 - v.exit);"
    "v.wave = Math.sin(v.angle + v.clock * 95);"
    "v.face = Math.mod(v.slot, 2) == 0 ? 1 : -1;"
    "v.radius = v.radius + (v.edge ? 0 : 0.021 * v.face * v.scale);"
)


PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:sunward",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/sunward"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {"active_time": SLOTS / RATE},
            "minecraft:emitter_rate_steady": {"spawn_rate": RATE * 2, "max_particles": SLOTS * 2},
            "minecraft:emitter_shape_point": {},
            "minecraft:particle_lifetime_expression": {"max_lifetime": "3.2 - v.emitter_age"},
            "minecraft:particle_initialization": {"per_update_expression": UPDATE},
            "minecraft:particle_motion_parametric": {
                "relative_position": ["v.radius * Math.cos(v.angle)", "v.grow * (0.94 + 0.42 * v.wave) + 0.65 * v.exit + (v.edge ? 0 : 0.021 * v.tilt * v.face * v.scale)",
                                      "v.radius * Math.sin(v.angle)"],
                "rotation": "v.face * (v.edge ? 17 + 15 * v.hit : 12 * v.wave + v.exit * 95)",
            },
            "minecraft:particle_appearance_billboard": {
                "size": ["(v.edge ? 0.046 : 0.256) * v.scale", "0.304 * v.scale"],
                "facing_camera_mode": "direction_z",
                "direction": {
                    "mode": "custom",
                    "custom_direction": ["v.face * Math.cos(v.cut)", "v.face * (v.edge ? -0.21 * v.wave : v.tilt)", "v.face * Math.sin(v.cut)"],
                },
                "uv": {
                    "texture_width": WIDTH, "texture_height": HEIGHT * len(FRAMES),
                    "uv": [0, "v.edge ? 38 : (v.hit > 0.7 ? 19 : 0)"], "uv_size": [WIDTH, HEIGHT],
                },
            },
        },
    },
}
