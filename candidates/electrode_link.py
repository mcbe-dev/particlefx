"""A tiled electrical discharge between two moving electrodes."""
from PIL import Image

TECHNIQUE = "tether"
TAGS = ["lightning", "beam"]
PREVIEW = {"width": 6, "height": 3.6, "floor": 1.25, "every": 4, "variables": {"dx": 0.25, "seconds": 1}}
PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:electrode_link",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/electrode_link"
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
                    "(v.len??1)*.5",
                    0.28125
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
                    "texture_width": 128,
                    "texture_height": 88,
                    "uv": [
                        "(v.back??0)*(128-16*(v.len??1))",
                        "1+44*(v.back??0)+11*Math.mod(Math.floor(v.particle_age*10),4)"
                    ],
                    "uv_size": [
                        "16*(v.len??1)",
                        9
                    ]
                }
            }
        }
    }
}


def texture():
    sheet = Image.new("RGBA", (128, 88))
    for frame, path in enumerate(("4455665432233444", "4432234456655444", "4454322344565544", "4445565433344544")):
        for x in range(128):
            y = 11 * frame + 1 + int(path[x % 16])
            for offset, color in [(-1, "55b4ff"), (1, "954bdc"), (0, "e9ffff")]:
                pixel = tuple(bytes.fromhex(color)) + (255,)
                sheet.putpixel((x, y + offset), pixel)
                sheet.putpixel((127 - x, y + offset + 44), pixel)
    return sheet
