"""뒤늦은 깨달음 · 한쪽 귀에서 시작한 작은 불빛이 머리 뒤를 스쳐 반대쪽 관자놀이에서 세 가닥으로 팍 튑니다."""
from pixels import sprite, strip

TAGS = ['glow', 'burst']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.821}
SECONDS = 3.642
COLORS = {'b': 'b5651c', 'c': 'e69b23', 'd': 'ffd85b', 'e': 'fff6be', 'f': 'fffff3'}
TILES = [
    (2, 2, """
dc
cb
"""),
    (1, 1, """
.de.
edc
.b.
"""),
    (1, 2, """
eedc
"""),
    (1, 1, """
.ef.
efe
.ed.
"""),
    (2, 1, """
e
d
c
"""),
    (1, 2, """
d.c
"""),
    (2, 2, """
b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 6, 6)


UPDATE = (
    "v.birth=1.681-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,3);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(v.j==0?.058:.891);"
    "v.d=v.j==0?.86:.582;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.j==0?.301*Math.cos(180*v.u):-.27-.336*v.e*Math.cos(41*v.j-69);"
    "v.y=v.j==0?1.529+.201*v.u+.337*v.s:1.73+.398*v.e*Math.sin(41*v.j-69);"
    "v.z=v.j==0?.134-.329*v.s:.181;"
    "v.turn=v.j==0?87*v.u:41*v.j-151;"
    "v.frame=v.j==0?(v.u<.21?0:v.u<.54?1:v.u<.81?2:3):v.u<.4?3:v.u<.71?4:v.u<.89?5:6;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.941):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:realization",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/realization"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.223
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 12
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.681-v.emitter_age"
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
                    "texture_height": 42,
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
