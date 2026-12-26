"""횃불 잔불 · 손에 든 횃불 끝에서 떨어진 숯덩이가 바닥에 닿아 납작하게 갈라지고 검게 식습니다."""
from pixels import sprite, strip

TAGS = ['drift', 'glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.94}
SECONDS = 3.88
COLORS = {'k': '351629', 'a': '7f1c2e', 'b': 'd53822', 'c': 'ff7929', 'd': 'ffc43e', 'e': 'ffffa2', 'f': 'ffffff'}
TILES = [
    (3, 3, """
.ed
fdb
cba
"""),
    (4, 3, """
dc
bb
ak
"""),
    (4, 3, """
c
b
a
"""),
    (2, 4, """
ddbbdd
baaaa.
"""),
    (1, 4, """
b..ccb.
..aa..
"""),
    (2, 4, """
a..a.
...k.
"""),
    (3, 4, """
k..k
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=1.8-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,2);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.08+.29*v.j);"
    "v.d=0.94;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.x=.42+.09*v.hand*v.e;"
    "v.y=1.32-1.26*Math.min(1,v.u*v.u/.4624);"
    "v.z=.46+.34*v.e*v.q;"
    "v.turn=0;"
    "v.frame=(v.u<0.17?0:(v.u<0.41?1:(v.u<0.68?2:(v.u<0.74?3:(v.u<0.84?4:(v.u<0.95?5:6))))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:pitch_drop",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/pitch_drop"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.173
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 9
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.8-v.emitter_age"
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
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 10,
                    "texture_height": 70,
                    "uv": [
                        "v.flip<0?10:0",
                        "10*v.frame"
                    ],
                    "uv_size": [
                        "10*v.flip",
                        10
                    ]
                }
            }
        }
    }
}
