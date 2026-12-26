"""향에 취함 · 향을 맡은 캐릭터의 코끝에서 작은 꽃 두 송이가 양옆으로 갈라져 눈썹 위를 지나다 꽃잎으로 흩어집니다."""
from pixels import sprite, strip

TAGS = ['icon', 'drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.81}
SECONDS = 3.62
COLORS = {'b': 'cc3c58', 'c': 'ff7982', 'd': 'ffa687', 'e': 'ffe2a9', 'g': 'ffda55'}
TILES = [
    (3, 3, """
ec
cb
"""),
    (1, 2, """
.d.d.
cdgdc
.cbc.
"""),
    (1, 1, """
.ed..
ed.ed
.dggd
dd.cd
.cd..
"""),
    (1, 2, """
.d..c
d.g..
...cd
"""),
    (1, 3, """
e...d
...c.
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
    "v.birth=1.67-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,1);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.time=v.t-(.12+.14*v.j);"
    "v.d=1.14;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.hand*(.11+.34*v.s);"
    "v.y=1.48+.68*v.e;"
    "v.z=.29+.04*v.s;"
    "v.turn=v.hand*(17+123*v.u);"
    "v.frame=v.u<.11?0:v.u<.24?1:v.u<.58?2:v.u<.75?3:v.u<.92?4:5;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.83):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:scent_dizzy",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/scent_dizzy"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.123
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 6
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.67-v.emitter_age"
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
            }
        }
    }
}
