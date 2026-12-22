"""Judgment swords descend in succession, flash on contact and break into gold flecks."""
from pixels import sprite, strip

TAGS = ["burst", "glow", "magic"]
PREVIEW = {"every": 1.85, "width": 3.9, "height": 3.9, "floor": 0}
SECONDS = 5.55

PALETTE = {"w": "fffef1", "y": "ffda54", "o": "df8521", "d": "804331", "a": "ffe8a5"}
ART = [
    ["....y....", "...ywy...", "....o....", "....d....", "....o....", "y...d...y", "oy.ywy.yo", ".oywawyo.", "..oywyo..", "...ywa...", "...ywa...", "...ywa...", "...ywa...", "...ywa...", "...ywa...", "...ywa...", "...ywa...", "...ywa...", "...awa...", "....w...."],
    ["", "", "", "", "", "....w....", "....w....", "...ywy...", "..ywwwy..", "yywwwwwyy", "..ywwwy..", "...ywy...", "....w....", "....w...."],
    [".........", "...yw....", "....o....", ".........", "....o....", "....d...y", "o..yw..y.", ".o.waw.o.", "..oy.yo..", "...yw....", "....wa...", "...y.a...", "...yw....", "....wa...", "...y.a...", "...ywa...", "....wa...", "...yw....", "...awa...", "........."],
    [".........", "....w....", ".........", ".........", "....o....", ".........", "o..yw..y.", ".o..aw...", "..oy..o..", "...yw....", ".....a...", "...y.....", "....w....", ".....a...", "...y.....", "....wa...", ".....a...", "...yw....", "....wa...", "........."],
    [".........", ".........", ".........", ".........", ".........", ".........", "o...w....", ".....w...", "...y.....", "....w....", ".........", "...y.....", ".........", ".........", ".........", ".....a...", ".........", "....w....", ".....a...", "........."],
]


def texture():
    return strip([sprite(rows, PALETTE) for rows in ART], 9, 20)


UPDATE = (
    "v.birth = 1.66 - v.particle_lifetime;"
    "v.slot = Math.clamp(Math.floor(v.birth * 30 - 0.001), 0, 15);"
    "v.i = Math.floor(v.slot / 2);"
    "v.sign = 1 - 2 * Math.mod(v.slot, 2);"
    "v.a = 13 + 137.5 * v.i;"
    "v.r = 0.45 + 0.125 * v.i;"
    "v.t = v.particle_age + v.birth - 0.07 - 0.092 * v.i;"
    "v.fall = Math.clamp(v.t / 0.24, 0, 1);"
    "v.flash = v.t >= 0.24 && v.t < 0.31;"
    "v.y = v.flash ? 0.24 : 0.59 + 1.76 * (1 - v.fall * v.fall);"
    "v.s = v.t < 0 || v.t > 0.87 ? 0 : (v.flash ? 0.76 : 0.65 * Math.min(1, v.t * 18));"
    "v.frame = v.flash ? 1 : (v.t < 0.57 ? 0 : 2 + Math.min(2, Math.floor((v.t - 0.57) * 10)));"
)


PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:sword_rain",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/sword_rain"},
        },
        "components": {
            "minecraft:emitter_lifetime_once": {"active_time": 0.54},
            "minecraft:emitter_rate_steady": {"spawn_rate": 60, "max_particles": 32},
            "minecraft:emitter_shape_point": {},
            "minecraft:particle_lifetime_expression": {"max_lifetime": "1.66 - v.emitter_age"},
            "minecraft:particle_initialization": {"per_update_expression": UPDATE},
            "minecraft:particle_motion_parametric": {
                "relative_position": ["v.r * Math.cos(v.a)", "v.y", "v.r * Math.sin(v.a)"],
                "rotation": "v.flash ? 0 : v.sign * 5 * Math.sin(v.a)",
            },
            "minecraft:particle_appearance_billboard": {
                "size": ["0.45 * v.s", "v.s"],
                "facing_camera_mode": "direction_z",
                "direction": {
                    "mode": "custom",
                    "custom_direction": ["v.sign * Math.sin(v.a) * 0.44", "0.14 * v.sign", "v.sign"],
                },
                "uv": {
                    "texture_width": 9, "texture_height": 20 * len(ART),
                    "uv": [0, "20 * v.frame"], "uv_size": [9, 20],
                },
            },
        },
    },
}
