"""버드나무 폭죽 · 한 점에서 솟구친 길고 가느다란 연두색 불길이 정점에서 나뭇가지처럼 휘어 늘어집니다."""
from pixels import sprite, strip

TAGS = ['burst', 'trail']
PREVIEW = {'width': 3.25, 'height': 3.15, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.436}
SECONDS = 4.872
COLORS = {'a': '335630', 'b': '628b30', 'c': '9cbd3c', 'd': 'c9e64b', 'e': 'feffc1', 'g': '62dd88'}
TILES = [
    (3, 3, """
.e.
.d.
.c.
.b.
"""),
    (3, 2, """
..eg
..dd
..cc
.bb.
a...
"""),
    (1, 3, """
..eddd..
.dc..cc.
db....cb
b......a
"""),
    (1, 2, """
..edc..
.c..cb.
b....ca
......b
......a
"""),
    (2, 3, """
d...ec
.....b
.....b
.....a
"""),
    (2, 3, """
.d..c.
..b...
....a.
"""),
    (3, 4, """
b..c
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.296-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,9);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.12+.103*v.i);"
    "v.d=1.572;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.r=Math.clamp((v.u-.16)*1.43,0,1);"
    "v.x=v.hand*(.081+(.516+.173*v.i)*v.r);"
    "v.y=.328+1.847*Math.sin(161*v.u)+.089*v.q;"
    "v.z=-.32+.208*v.q;"
    "v.turn=v.hand*25*(1-v.u);"
    "v.frame=(v.u<0.18?0:(v.u<0.36?1:(v.u<0.51?2:(v.u<0.63?3:(v.u<0.77?4:(v.u<0.91?5:6))))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.942):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:willow_burst",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/willow_burst"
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
                "max_lifetime": "2.296-v.emitter_age"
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
