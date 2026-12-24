"""Twin Shackle. Fire two steel chains from the shoulders and trigger Chain Bind once on contact."""
from PIL import Image

TECHNIQUE = "shackle"
TAGS = ["structure", "trail", "magic"]
PREVIEW = {"width": 7, "height": 4, "floor": 1.68, "every": 5.2,
           "variables": {"width": 3, "height": 0.4375, "copies": 4, "seconds": 1,
                         "nx": 0, "nz": 1, "roll": 0, "back": 0}}
SECONDS = 5.2

# Only the contact emitter outlives the timeline key. Every strip ends before it.
PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {"identifier": "mcfx:twin_shackle", "basic_render_parameters": {
            "material": "particles_alpha", "texture": "textures/particle/mcfx/twin_shackle"}},
        "events": {"bind": {"particle_effect": {"effect": "mcfx:chain_bind", "type": "emitter"}}},
        "components": {
            "minecraft:emitter_lifetime_once": {"active_time": "(v.impact??0)?0.16:0.025"},
            "minecraft:emitter_lifetime_events": {"timeline": {"0.1": "bind"}},
            "minecraft:emitter_rate_instant": {"num_particles": 1},
            "minecraft:emitter_shape_point": {},
            "minecraft:particle_lifetime_expression": {"max_lifetime": "v.seconds??0.065"},
            "minecraft:particle_motion_parametric": {"relative_position": [0, 0, 0], "rotation": "v.roll??0"},
            "minecraft:particle_appearance_billboard": {
                "size": ["(v.width??0)/2", "(v.height??0)/2"], "facing_camera_mode": "direction_z",
                "direction": {"mode": "custom", "custom_direction": ["v.nx??0", "v.ny??0", "v.nz??1"]},
                "uv": {"texture_width": 96, "texture_height": 18,
                       "uv": ["(v.back??0)*(96-12*(v.copies??1))+(1-(v.back??0))*(v.trim??0)", "1+9*(v.back??0)"],
                       "uv_size": ["12*(v.copies??1)-(v.trim??0)", 7]},
            },
        },
    },
}


def texture():
    motif = ("..sssss.....", ".swwwwgs....", "wg...sgggggw", "wg..swwwgggw",
             "gg...sdddddg", ".gggggds....", "..ddddd.....")
    colors = {"s": "b3bccb", "w": "eef2f8", "g": "747e92", "d": "3f465a"}
    sheet = Image.new("RGBA", (96, 18))
    for y, row in enumerate(motif):
        for x in range(96):
            key = row[x % 12]
            if key != ".":
                pixel = tuple(bytes.fromhex(colors[key])) + (255,)
                sheet.putpixel((x, y + 1), pixel)
                sheet.putpixel((95 - x, y + 10), pixel)
    return sheet
