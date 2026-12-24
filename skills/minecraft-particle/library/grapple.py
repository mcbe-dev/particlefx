"""A steel grappling chain that extends, latches onto the first hit and retracts."""
from PIL import Image

TECHNIQUE = "grapple"
TAGS = ["structure", "trail"]
PREVIEW = {"width": 6, "height": 3.6, "floor": 1.25, "every": 3.5,
           "variables": {"width": 3, "height": 0.4375, "copies": 4, "seconds": 1,
                         "nx": 0, "nz": 1, "roll": 0, "back": 0}}
PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:grapple",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/grapple"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.05
            },
            "minecraft:emitter_rate_instant": {
                "num_particles": 1
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "v.seconds??1"
            },
            "minecraft:particle_motion_parametric": {
                "relative_position": [
                    0,
                    0,
                    0
                ],
                "rotation": "v.roll??0"
            },
            "minecraft:particle_appearance_billboard": {
                "size": [
                    "v.width/2",
                    "v.height/2"
                ],
                "facing_camera_mode": "direction_z",
                "direction": {
                    "mode": "custom",
                    "custom_direction": [
                        "v.nx??0",
                        0,
                        "v.nz??1"
                    ]
                },
                "uv": {
                    "texture_width": 96,
                    "texture_height": 18,
                    "uv": [
                        "v.back*(96-12*v.copies)+(1-v.back)*(v.trim??0)",
                        "1+9*v.back"
                    ],
                    "uv_size": [
                        "12*v.copies-(v.trim??0)",
                        7
                    ]
                }
            }
        }
    }
}


def texture():
    motif = ("..sssss.....", ".swwwwgs....", "wg...sgggggw", "wg..swwwgggw",
             "gg...sdddddg", ".gggggds....", "..ddddd.....")
    colors = {"s": "8799ad", "w": "e8f6ff", "g": "52637e", "d": "28344f"}
    sheet = Image.new("RGBA", (96, 18))
    for y, row in enumerate(motif):
        for x in range(96):
            key = row[x % 12]
            if key != ".":
                pixel = tuple(bytes.fromhex(colors[key])) + (255,)
                sheet.putpixel((x, y + 1), pixel)
                sheet.putpixel((95 - x, y + 10), pixel)
    return sheet
