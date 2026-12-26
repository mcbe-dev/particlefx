"""밑밥 뿌리기 · 손에서 뿌린 밑밥 알갱이가 앞쪽으로 넓게 퍼지고 수면에 닿을 때마다 하얀 물점이 솟습니다."""
from pixels import sprite, strip

TAGS = ['trail', 'burst']
PREVIEW = {'width': 5.31, 'height': 3.85, 'focus_z': 1.52, 'body': True, 'floor': 0, 'every': 1.73}
SECONDS = 3.46
COLORS = {'a': '67422c', 'b': '9e6c42', 'c': 'c8985a', 'd': 'edc886', 'g': '6acbdd', 'x': 'cffff3'}
TILES = [
    (3, 3, """
dc
cb
"""),
    (3, 3, """
cb
ba
"""),
    (3, 3, """
b
"""),
    (2, 3, """
x.g.
gg.g
"""),
    (1, 3, """
.x..x
g...g
"""),
    (2, 3, """
g..x
"""),
    (3, 3, """
g
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.j=v.particle_random_1*20;"
    "v.t=v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.17*v.q);"
    "v.d=.88+.31*v.particle_random_2;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.r=Math.min(1,v.u/.66);"
    "v.b=Math.clamp((v.u-.66)*3,0,1);"
    "v.x=.39*(1-v.r)+v.r*.97*Math.cos(v.a);"
    "v.y=1.06*(1-v.r*v.r)+.34*Math.sin(v.r*180)+.058+.16*Math.sin(180*v.b);"
    "v.z=.42+v.r*(1.05+1.53*v.q);"
    "v.turn=v.u<.66?220*v.u:0;"
    "v.frame=v.u<.19?0:v.u<.39?1:v.u<.66?2:v.u<.73?3:v.u<.84?4:v.u<.94?5:6;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.64+.31*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:bait_scatter",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/bait_scatter"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.673
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 13
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": 1.59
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
                    "texture_height": 56,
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
