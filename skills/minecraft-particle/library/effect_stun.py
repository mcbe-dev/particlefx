"""Stun: smiling yellow stars and pink dizzy spirals that circle the head while small bubbles pop: knockouts, daze."""
from PIL import Image

from status import film, paint

PREVIEW = {"every": 3.0, "width": 2.8, "height": 3.4, "floor": 0.05, "body": True}
SECONDS = 6.0
CELL = 12
SPRITES = film("""
.....g...... ...kkkkkk... ............ ............ ............
....gSg..... .kkkkkkkkkk. ............ ............ ............
....gSg..... .kk......kk. ............ ............ .....bb.....
ggggSssgggg. kk........kk ...bbbb..... ............ ...b....b...
gSSSssssssg. kk..kkkk..kk ..bwwBBb.... .....bb..... ............
.gssesessg.. K..kkkkkk.kk ..bwBBBb.... ....bwBb.... ..b......b..
..gpssspg... ...kk..kk.kk ..bBBBBb.... ....bBBb.... ..b......b..
..gsssssg... ...kk.kKK.kk ..bBBBBb.... .....bb..... ............
.gsssgsssg.. ...kk.....kk ...bbbb..... ............ ...b....b...
.gsgg.ggsg.. ...Kkk...kkK ............ ............ .....bb.....
.gg.....gg.. ....Kkkkkkk. ............ ............ ............
............ .....KKKKK.. ............ ............ ............
""")
PALETTE = {"g": "d08214", "s": "ffe24a", "S": "fff6a0", "e": "4a2616", "p": "ff7a86", "k": "ff80be", "K": "ce4696",
           "b": "ff8cb4", "B": "ffd6e4", "w": "ffffff"}

AGE = "variable.particle_age"
LIFE = "variable.particle_lifetime"
RINGED = f"{LIFE} > 2"
SLOT = f"Math.round(({LIFE} - 3) * 50)"
ODD = f"Math.mod({SLOT}, 2)"
ANGLE = f"({SLOT} * 102 + {AGE} * 120)"
SCATTER = "(variable.particle_random_1 * 360)"
NEAR = "(0.25 + variable.particle_random_2 * 0.15)"
GROW = f"0.19 * Math.clamp({AGE} * 6, 0, 1) * ({RINGED} ? Math.clamp(({LIFE} - {AGE}) * 6, 0, 1) : 1)"


def texture():
    image = Image.new("RGBA", (CELL * len(SPRITES), CELL))
    for index, rows in enumerate(SPRITES):
        image.paste(paint([rows], PALETTE), (index * CELL, 0))
    return image


PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:effect_stun",
            "basic_render_parameters": {"material": "particles_alpha", "texture": "textures/particle/mcfx/effect_stun"},
        },
        "components": {
            "minecraft:emitter_local_space": {"position": True, "rotation": False},
            "minecraft:emitter_lifetime_once": {"active_time": 2.6},
            "minecraft:emitter_rate_steady": {"spawn_rate": "variable.emitter_age < 0.45 ? 10 : 2", "max_particles": 20},
            "minecraft:emitter_shape_point": {},
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "variable.emitter_age < 0.46 ? 3 + Math.floor(variable.emitter_age * 10 + 0.3) * 0.02"
                                " : 1.1 + variable.particle_random_3 * 0.4"},
            "minecraft:particle_motion_parametric": {
                "relative_position": [
                    f"{RINGED} ? Math.cos({ANGLE}) * 0.58 : Math.cos({SCATTER}) * {NEAR}",
                    f"{RINGED} ? 2.05 + Math.sin({AGE} * 120 + 40) * 0.07 + Math.sin({AGE} * 480) * 0.03 : 1.9 + {AGE} * 0.45",
                    f"{RINGED} ? Math.sin({ANGLE}) * 0.58 : Math.sin({SCATTER}) * {NEAR}"],
                "rotation": f"{RINGED} ? ({ODD} > 0.5 ? {AGE} * 240 : Math.sin({AGE} * 300) * 18) : 0"},
            "minecraft:particle_appearance_billboard": {
                "size": [GROW, GROW],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": CELL * len(SPRITES), "texture_height": CELL,
                    "uv": [f"({RINGED} ? {ODD} : ({LIFE} - {AGE} < 0.12 ? 4 : (variable.particle_random_4 > 0.5 ? 3 : 2)))"
                           f" * {CELL}", 0],
                    "uv_size": [CELL, CELL],
                },
            },
        },
    },
}
