"""어깨에 쌓이는 진눈깨비 · 비스듬히 날린 진눈깨비가 어깨에 쌓여 흰 띠를 만들고 어깨를 따라 바깥쪽부터 녹습니다."""
from pixels import sprite, strip

TAGS = ['drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.38}
SECONDS = 4.76
COLORS = {'k': '263958', 'a': '426697', 'b': '6792c9', 'c': '8bb9dc', 'd': 'b3daf0', 'e': 'e2f7ff', 'f': 'ffffff'}
TILES = [
    (3, 3, """
.e
d.
"""),
    (3, 3, """
fe
.d
"""),
    (1, 3, """
.fef.
.cdc.
"""),
    (1, 2, """
.efee
eddfd
bcba.
"""),
    (1, 3, """
.ed..
.cbc.
"""),
    (2, 3, """
.c.b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.26-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,9);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.a=137.51*v.j;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.09+.087*v.j);"
    "v.d=1.92-.087*v.j;"
    "v.land=Math.clamp(v.time/.33,0,1);"
    "v.x=v.hand*(.27+.04*v.i)-.24*(1-v.land);"
    "v.y=1.386+(1-v.land)*(.91+.28*v.r);"
    "v.z=.123*Math.cos(v.a)+.23*(1-v.land);"
    "v.turn=0;"
    "v.frame=v.land<.57?0:(v.land<1?1:(v.t<1.1?2:(v.t<1.61-.057*v.i?3:(v.t<1.87-.041*v.i?4:5))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.56):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:sleet_collar",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/sleet_collar"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.523
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 30
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.26-v.emitter_age"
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
                "facing_camera_mode": "lookat_xyz",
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
                }
            },
            "minecraft:particle_appearance_lighting": {}
        }
    }
}
