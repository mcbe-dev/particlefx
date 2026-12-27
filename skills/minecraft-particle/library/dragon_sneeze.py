"""꼬마 용의 재채기 · 콧등에서 두 번 불씨가 깜박인 뒤 양 콧구멍에서 짧은 불꽃 두 가닥이 갈라져 앞으로 쏟아집니다."""
from pixels import sprite, strip

TAGS = ['burst', 'cloud']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.86}
SECONDS = 3.72
COLORS = {'a': '7f1c2e', 'b': 'd53822', 'c': 'ff7929', 'd': 'ffc43e', 'e': 'ffffa2', 'f': 'ffffff', 'g': '7e6169', 'x': 'c69983'}
TILES = [
    (2, 2, """
d
c
"""),
    (2, 2, """
e
d
"""),
    (1, 1, """
.ed.
eddc
.ba.
"""),
    (1, 1, """
.ef.
dfed
edcb
.ba.
"""),
    (1, 1, """
.dc.
ggbg
.ag.
"""),
    (1, 2, """
.x.g
g..g
"""),
    (2, 2, """
g
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 6, 6)


UPDATE = (
    "v.birth=1.72-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,6);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(v.j==0?.085:.53+.073*Math.floor((v.j-1)/2));"
    "v.d=v.j==0?.49:.63+.09*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.j==0?0:v.hand*(.068+.36*v.e);"
    "v.y=v.j==0?1.58:1.564-.31*v.s+.19*v.u*v.u;"
    "v.z=v.j==0?.26:.31+1.16*v.e;"
    "v.turn=v.hand*40*v.e;"
    "v.frame=v.j==0?(v.u<.28?1:v.u<.63?0:v.u<.87?1:6):v.u<.16?2:v.u<.36?3:v.u<.54?4:v.u<.81?5:6;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.71+.25*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:dragon_sneeze",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/dragon_sneeze"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.373
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 21
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.72-v.emitter_age"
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
