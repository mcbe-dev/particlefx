"""눈길 해빙 · 뜨거운 물이 지나간 자리의 눈이 가운데부터 녹아 갈색 땅과 푸른 물길이 드러납니다."""
from pixels import sprite, strip

TAGS = ['structure']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.95}
SECONDS = 5.9
COLORS = {'k': '263958', 'a': '426697', 'b': '6792c9', 'c': '8bb9dc', 'd': 'b3daf0', 'e': 'e2f7ff', 'f': 'ffffff', 'g': '563d36', 'x': '9a6742', 'y': '4fabcd'}
TILES = [
    (2, 3, """
.deed.
feefed
deedcb
"""),
    (1, 3, """
.ffdeed.
edccceee
eecbcbcc
dcdbbcdd
"""),
    (1, 3, """
.fdyyde.
ecyyxyde
edyxgyce
cbyyxbcd
"""),
    (1, 3, """
.dcgxyd.
ecgxxgye
eyygxxyb
dggyxbcb
"""),
    (1, 3, """
.c.gxy..
.bxxg..a
.yg..x.b
"""),
    (2, 4, """
c..a.g
.b....
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.83-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,7);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.12+.11*v.j);"
    "v.d=1.53+.1*v.r;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=.147*v.hand;"
    "v.y=.023+.001*v.j;"
    "v.z=-1.12+.317*v.j;"
    "v.turn=90-v.h;"
    "v.frame=(v.u<0.11?0:(v.u<0.29?1:(v.u<0.48?2:(v.u<0.71?3:(v.u<0.88?4:5)))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.37):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:melt_crust",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/melt_crust"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.423
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 24
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.83-v.emitter_age"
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
                    "0.3125*v.size",
                    "0.3125*v.size"
                ],
                "facing_camera_mode": "direction_z",
                "uv": {
                    "texture_width": 10,
                    "texture_height": 60,
                    "uv": [
                        "v.flip<0?10:0",
                        "10*v.frame"
                    ],
                    "uv_size": [
                        "10*v.flip",
                        10
                    ]
                },
                "direction": {
                    "mode": "custom",
                    "custom_direction": [
                        0,
                        -1,
                        0
                    ]
                }
            },
            "minecraft:particle_appearance_lighting": {}
        }
    }
}
