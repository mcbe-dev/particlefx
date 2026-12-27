"""한가운데 명중 · 과녁의 중심을 파고든 흰 점에서 네 금빛 화살표가 바깥쪽으로 튄 뒤 다시 한가운데를 가리킵니다."""
from pixels import sprite, strip

TAGS = ['burst', 'glow']
PREVIEW = {'width': 3.25, 'height': 3.15, 'focus_z': 0.0, 'body': False, 'floor': 1.15, 'every': 1.74}
SECONDS = 3.48
COLORS = {'a': '77391f', 'b': 'b5651c', 'c': 'e69b23', 'd': 'ffd85b', 'e': 'fff6be', 'f': 'fffff3'}
TILES = [
    (1, 1, """
..e..
.efe.
efefe
.efe.
..d..
"""),
    (1, 2, """
..f..
.efe.
edcde
.a.a.
"""),
    (2, 2, """
.ed.
dcdb
baab
"""),
    (1, 2, """
..ed..
.eddb.
dbaaba
"""),
    (1, 3, """
.e..e
b..a.
"""),
    (2, 3, """
e..c
"""),
    (3, 3, """
d
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.6-v.particle_lifetime;"
    "v.id=Math.clamp(Math.floor(v.birth*30-0.001),0,9);"
    "v.j=Math.floor(v.id/2);"
    "v.side=1-2*Math.mod(v.id,2);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(v.j==0?.09:.37);"
    "v.d=v.j==0?.39:.91;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.b=90*v.j;"
    "v.r=v.j==0?0:.17+.44*Math.sin(180*Math.min(1,v.u*1.52));"
    "v.x=v.r*Math.sin(v.b);"
    "v.y=v.r*Math.cos(v.b);"
    "v.z=0.024;"
    "v.turn=v.j==0?0:v.side*(180+v.b);"
    "v.frame=v.j==0?(v.u<.53?0:v.u<.79?5:6):v.u<.17?1:v.u<.42?2:v.u<.79?3:v.u<.92?4:5;"
    "v.flip=v.side;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
    "v.axis=v.h-90+0;"
    "v.pitch=0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:bullseye_flare",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/bullseye_flare"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.34333
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 20
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.6-v.emitter_age"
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
                    "texture_height": 56,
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
