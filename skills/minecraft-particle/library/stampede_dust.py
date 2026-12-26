"""발굽 쇄도 · 세 갈래 발굽 자국이 전방으로 질주하며 흙먼지를 뒷발로 걷어 올립니다."""
from pixels import sprite, strip

TAGS = ['trail', 'cloud']
PREVIEW = {'width': 5.83, 'height': 3.85, 'focus_z': 1.77, 'body': True, 'floor': 0, 'every': 2.09}
SECONDS = 4.18
COLORS = {'k': '352437', 'a': '6e4942', 'b': '976a4f', 'c': 'bc956e', 'd': 'dfbb84', 'e': 'f3dbb4', 'f': 'fff5ea'}
TILES = [
    (2, 3, """
ec.cde
cb..cb
.bbbb.
"""),
    (1, 3, """
eda.dea
da..cba
cb..ba.
.bbaa..
"""),
    (2, 3, """
.e..c.
.dc..a
acbba.
.abb..
"""),
    (2, 3, """
..dd.
.dcba
cbaa.
.a...
"""),
    (2, 3, """
.c.a..
...ba.
a.....
"""),
    (4, 4, """
.a
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=1.95-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,14);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.sa=Math.sin(v.a);"
    "v.time=v.t-(.09+.071*v.j);"
    "v.d=0.61;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=.76*(Math.mod(v.j,3)-1)+.095*v.hand;"
    "v.y=.13+.39*v.u*v.u;"
    "v.z=.9+.64*Math.floor(v.j/3)-.23*v.u;"
    "v.turn=v.sa*29*v.u;"
    "v.frame=(v.u<0.09?0:(v.u<0.29?1:(v.u<0.47?2:(v.u<0.74?3:(v.u<0.89?4:5)))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.17-.24*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:stampede_dust",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/stampede_dust"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.773
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 45
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.95-v.emitter_age"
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
                    "texture_height": 60,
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
