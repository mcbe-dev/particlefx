"""장미 반격 · 피격 지점에서 장미가 활짝 핀 뒤 붉은 꽃잎이 하나씩 앞으로 튕겨 나갑니다."""
from pixels import sprite, strip

TAGS = ['burst', 'trail']
PREVIEW = {'width': 5.57, 'height': 3.85, 'focus_z': 1.64, 'body': True, 'floor': 0, 'every': 1.93}
SECONDS = 3.86
COLORS = {'k': '351b36', 'a': '7c193a', 'b': 'c52a4a', 'c': 'fa4857', 'd': 'ff936c', 'e': 'ffd79b', 'f': 'fffbed', 'g': '559539', 'x': 'a6cb45'}
TILES = [
    (3, 3, """
..d.
.dca
gcbg
.ga.
"""),
    (2, 2, """
..eee.
.eddcb
cdccba
.baab.
.ggga.
"""),
    (1, 2, """
..ded..
.edcccd
ddbaadb
ccbcdcb
.cbbbb.
.gaggg.
"""),
    (2, 3, """
..ed.
.dcb.
bba..
"""),
    (3, 4, """
.db.
ca..
"""),
    (4, 4, """
.c
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=1.79-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,6);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.ca=Math.cos(v.a);"
    "v.sa=Math.sin(v.a);"
    "v.time=v.t-(.36);"
    "v.d=1.16;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.fire=Math.clamp(2.13*(v.u-.31-.027*v.j),0,1);"
    "v.x=v.sa*(.13+v.fire*.69);"
    "v.y=1.04+v.ca*(.13+v.fire*.48)+.27*v.s*v.fire;"
    "v.z=.85+2.56*v.fire;"
    "v.turn=v.a+226*v.fire;"
    "v.frame=(v.u<0.1?0:(v.u<0.21?1:(v.u<0.39?2:(v.u<0.71?3:(v.u<0.9?4:5)))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.95):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:thorn_return",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/thorn_return"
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
                "max_lifetime": "1.79-v.emitter_age"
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
