"""통 조이기 · 나무통 밑면에서 호출하면 철테 조각들이 둥글게 맞물리고 맨 앞 이음새에 못이 들어갑니다."""
from pixels import sprite, strip

TAGS = ['structure']
PREVIEW = {'width': 3.25, 'height': 3.15, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.32}
SECONDS = 4.64
COLORS = {'a': '45425e', 'b': '686686', 'c': '8c9bb3', 'd': 'b8c5ce', 'e': 'e5f3f0', 'g': 'e89625', 'x': 'ffe186'}
TILES = [
    (2, 3, """
ddc
cba
"""),
    (2, 2, """
eddc
cccb
bbaa
"""),
    (1, 2, """
edddc
bccba
abbba
"""),
    (1, 2, """
edxdd
bcgca
abbba
"""),
    (1, 3, """
c..c.
..b.
"""),
    (3, 3, """
c
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.18-v.particle_lifetime;"
    "v.id=Math.clamp(Math.floor(v.birth*30-0.001),0,19);"
    "v.j=Math.floor(v.id/2);"
    "v.side=1-2*Math.mod(v.id,2);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(0.72);"
    "v.d=1.23;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.r=.46+.31*(1-v.e);"
    "v.x=v.r*Math.sin(v.j*36);"
    "v.y=.49+.22*(1-v.e);"
    "v.z=v.r*Math.cos(v.j*36);"
    "v.turn=0;"
    "v.frame=v.u<.18?0:v.u<.36?1:v.u<.83?(v.j==0&&v.u>.55?3:2):v.u<.94?4:5;"
    "v.flip=v.side;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.958):0;"
    "v.axis=v.h-90+v.j*36;"
    "v.pitch=0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:barrel_hoop",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/barrel_hoop"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.67667
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 40
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.18-v.emitter_age"
            },
            "minecraft:particle_initialization": {
                "per_update_expression": UPDATE
            },
            "minecraft:particle_motion_parametric": {
                "relative_position": [
                    "v.z*Math.cos(v.h)-v.x*Math.sin(v.h)",
                    "v.y",
                    "v.z*Math.sin(v.h)+v.x*Math.cos(v.h)"
                ],
                "rotation": "v.turn"
            },
            "minecraft:particle_appearance_billboard": {
                "size": [
                    "0.25*v.size",
                    "0.25*v.size"
                ],
                "facing_camera_mode": "direction_z",
                "uv": {
                    "texture_width": 8,
                    "texture_height": 48,
                    "uv": [
                        "v.flip<0?8:0",
                        "8*v.frame"
                    ],
                    "uv_size": [
                        "8*v.flip",
                        8
                    ]
                },
                "direction": {
                    "mode": "custom",
                    "custom_direction": [
                        "-v.side*Math.sin(v.axis)*Math.cos(v.pitch)",
                        "v.side*Math.sin(v.pitch)",
                        "v.side*Math.cos(v.axis)*Math.cos(v.pitch)"
                    ]
                }
            }
        }
    }
}
