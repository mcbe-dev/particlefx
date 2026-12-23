"""Placement preview: mint brackets rise from the four corners of a single block."""
from pixels import sprite, strip

PREVIEW = {"every": 2.4, "width": 2.1, "height": 2.1, "floor": 0.0}
SECONDS = 4.80

COUNT = 3


def texture():
    palette = {"w": "e6fff2", "m": "61ffc4", "s": "179a89"}
    wall, base, scan = [], [], []
    for y in range(24):
        # The horizontal cap is culled from below, so the walls also carry its rim.
        edge = min(y, 23-y)
        row = "ms" if edge == 1 else "m" if edge < 5 else "s" if edge == 8 else ""
        if y == 0:
            row = "w" + "m" * 11
        elif y == 23:
            row = "wmsss"
        wall.append(row.ljust(12, ".") + row[::-1].rjust(12, "."))
        base.append("".join("w" if min(x, 23-x) + min(y, 23-y) <= 1 else
                            "m" if min(x, y, 23-x, 23-y) == 0 else
                            "s" if x in (7, 15) or y in (7, 15) else "." for x in range(24)))
        scan.append("".join("m" if min(x, y, 23-x, 23-y) == 0 else "." for x in range(24)))
    return strip([sprite(rows, palette) for rows in (wall, base, scan)], 24, 24)


UPDATE = (
    "v.birth = 2.2 - v.particle_lifetime;"
    "v.t = v.birth + v.particle_age;"
    "v.i = Math.clamp(Math.floor(v.birth * 24 - 0.001), 0, 9);"
    "v.wall = v.i >= 2;"
    "v.a = Math.floor((v.i - 2) / 2) * 90;"
    "v.face = Math.mod(v.i, 2) == 0 ? 1 : -1;"
    "v.span = 0.5 * Math.clamp(Math.min(v.t, 2.2 - v.t) * 6, 0, 1);"
    "v.h = Math.sin(90 * Math.clamp(Math.min(v.t - 0.42, 2.05 - v.t) * 2.4, 0, 1));"
    "v.r = v.wall ? v.span : 0;"
)


PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:build_stamp",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/build_stamp"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {"active_time": 0.42},
            "minecraft:emitter_rate_steady": {"spawn_rate": 48, "max_particles": 40},
            "minecraft:emitter_shape_point": {},
            "minecraft:particle_lifetime_expression": {"max_lifetime": "2.2 - v.emitter_age"},
            "minecraft:particle_initialization": {"per_update_expression": UPDATE},
            "minecraft:particle_motion_parametric": {
                "relative_position": ["v.r * Math.cos(v.a)", "0.02 + v.h * (v.wall ? 0.5 : v.i)", "v.r * Math.sin(v.a)"],
                "rotation": "0",
            },
            "minecraft:particle_appearance_billboard": {
                "size": ["v.span", "v.wall ? 0.5 * v.h : v.span"],
                "facing_camera_mode": "direction_z",
                "direction": {"mode": "custom", "custom_direction": ["v.wall ? v.face * Math.cos(v.a) : 0", "v.wall ? 0 : -1", "v.wall ? v.face * Math.sin(v.a) : 0"]},
                "uv": {
                    "texture_width": 24, "texture_height": 24 * COUNT,
                    "uv": [0, "24 * (v.wall ? 0 : 1 + v.i)"], "uv_size": [24, 24],
                },
            },
        },
    },
}
