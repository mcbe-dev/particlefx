"""염수 침전 · 맑은 소금물 속에 작고 반듯한 결정들이 맺힙니다. 결정끼리 붙으면서 바닥으로 가라앉아 흰 층을 남깁니다."""
from pixels import sprite, strip

TAGS = ['drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.94}
SECONDS = 5.88
COLORS = {'k': '32586b', 'a': '578092', 'b': '7fadb2', 'c': 'a6caca', 'd': 'cae5d9', 'e': 'e9f7e5', 'f': 'fffff7'}
TILES = [
    (3, 3, """
.c
d.
"""),
    (2, 3, """
.ed.
.dc.
"""),
    (2, 2, """
fe.
efd
.dc
"""),
    (1, 3, """
.efd.
fedef
"""),
    (1, 3, """
.ffde.
edcccb
"""),
    (1, 3, """
d..b.
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.82-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,12);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.11+.078*v.j);"
    "v.d=1.53+.13*v.r;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.fall=Math.min(1,v.u/.69);"
    "v.x=(.91-.13*v.u)*Math.cos(v.a);"
    "v.y=.083+(1.08+.56*v.r)*(1-v.fall*v.fall);"
    "v.z=.51*Math.sin(v.a);"
    "v.turn=v.hand*72*(1-v.fall);"
    "v.frame=(v.u<0.14?0:(v.u<0.28?1:(v.u<0.46?2:(v.u<0.69?3:(v.u<0.91?4:5)))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.78+.22*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:brine_snow",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/brine_snow"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.673
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 39
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.82-v.emitter_age"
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
