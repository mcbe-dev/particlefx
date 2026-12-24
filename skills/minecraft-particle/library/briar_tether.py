"""A live thorn cord woven from two stems with red buds. Supply the endpoints via Script API."""
from PIL import Image
from pixels import sprite

TECHNIQUE = "tether"
TAGS = ['trail', 'magic', 'structure']
PREVIEW = {'width': 6, 'height': 3.6, 'every': 3, 'floor': 1.25}
SECONDS = 6

VINE = dict(d="243728",m="427436",l="8dbd43",a="d4ed79",b="741f46",r="d33852",p="ff8975",w="ffe68c")


def texture():
    bud = sprite(["..p.p..",".prrrr.","brpwrpb","brrprrb",".bbrbb.",".lmdml."], VINE)
    leaf = sprite(["alll.","mamlm",".mmad","..ddd"], VINE)
    tile = {}
    for x in range(32):
        if x%8 == 4:
            for i in range(4):
                tile[x+i//2,6+(i+2)*(1 if x%16==4 else -1)] = VINE["dmwa"[i]]
        for s in (0,1):
            y = int("4566777766544444"[(x+8*s)%16])
            for i,c in enumerate(("dml" if (x//8)%2==s else "mdl")):
                tile[x,y+1-i] = VINE[c]
    for (x,y),c in leaf.items():
        tile[x+7,y+1] = tile[26-x,10-y] = c
    tile.update({(x+13,y+2):c for (x,y),c in bud.items()})
    sheet = Image.new("RGBA",(128,28))
    for repeats in range(4):
        for (x,y),c in tile.items():
            px = x+32*repeats
            color = tuple(bytes.fromhex(c))+(255,) if isinstance(c,str) else c
            sheet.putpixel((px,y+1),color)
            sheet.putpixel((127-px,y+15),color)
    return sheet


PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:briar_tether",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/briar_tether"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.05
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 1
            },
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
                    "(v.len??4)/2",
                    0.375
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
                    "texture_height": 28,
                    "uv": [
                        "(v.back??0)*(128-16*(v.len??4))",
                        "1+14*(v.back??0)"
                    ],
                    "uv_size": [
                        "16*(v.len??4)",
                        12
                    ]
                }
            }
        }
    }
}
