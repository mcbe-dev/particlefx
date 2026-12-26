"""코끝 간질임 · 앞쪽의 작은 꽃가루가 코끝으로 모이고 콧방울 양쪽에 짧은 떨림 두 번이 생깁니다."""
from pixels import sprite, strip

TAGS = ['drift', 'trail']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.47}
SECONDS = 2.94
COLORS = {'b': 'b5651c', 'c': 'e69b23', 'd': 'ffd85b', 'e': 'fff6be'}
TILES = [
    (2, 2, """
ed
db
"""),
    (2, 2, """
d
c
"""),
    (2, 2, """
c
"""),
    (1, 1, """
..e.
.dc.
b...
"""),
    (1, 2, """
.d.
..c
"""),
    (1, 2, """
c..b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 6, 6)


UPDATE = (
    "v.birth=1.33-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,7);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.a=137.51*v.j;"
    "v.time=v.t-(v.j<4?.09+.086*v.j:.594+.246*Math.floor((v.j-4)/2));"
    "v.d=v.j<4?.56:.26;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.hand*(v.j<4?.31*(1-v.u):.089+.107*v.s);"
    "v.y=v.j<4?1.19+.339*v.e+.11*v.s*Math.sin(v.a):1.52+.038*v.s;"
    "v.z=v.j<4?.24+.83*(1-v.u):.26;"
    "v.turn=v.j<4?v.a+147*v.u:v.hand*21;"
    "v.frame=v.j<4?(v.u<.39?0:v.u<.84?1:2):(v.u<.57?3:v.u<.88?4:5);"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.67):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:nose_twitch",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/nose_twitch"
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
                "max_lifetime": "1.33-v.emitter_age"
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
                    "0.1875*v.size",
                    "0.1875*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 6,
                    "texture_height": 36,
                    "uv": [
                        "v.flip<0?6:0",
                        "6*v.frame"
                    ],
                    "uv_size": [
                        "6*v.flip",
                        6
                    ]
                }
            }
        }
    }
}
