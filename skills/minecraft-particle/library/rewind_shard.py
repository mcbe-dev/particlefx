"""거슬러 박힌 파편 · 멀어지던 금빛 파편이 원래의 구멍으로 다시 박혔다가 뒤쪽에서 작은 잿가루로 터집니다."""
# Spawn at the exact hit point. PREVIEW.floor gives the display height only.
from pixels import sprite, strip

TAGS = ['burst', 'trail']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 1.08, 'every': 1.71}
SECONDS = 3.42
COLORS = {'k': '3e2427', 'a': '754132', 'b': 'ae6231', 'c': 'de933c', 'd': 'fac855', 'e': 'fff3a0', 'f': 'ffffff', 'g': '6e6665', 'x': '95837a'}
TILES = [
    (1, 3, """
.....ee
....edc
..edcb.
cbbba..
"""),
    (2, 3, """
...ed.
..cba.
.cbaa.
ba....
"""),
    (2, 4, """
.dec..
c..b.a
"""),
    (2, 4, """
.xg..
gg..a
"""),
    (3, 4, """
g..a
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.j=v.particle_random_1*20;"
    "v.t=v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.ca=Math.cos(v.a);"
    "v.sa=Math.sin(v.a);"
    "v.time=v.t-(0.08);"
    "v.d=1.01+.29*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.end=Math.max(0,(v.u-.61)/.39);"
    "v.rad=.74*Math.abs(Math.sin(289*Math.min(.62,v.u)))+.41*v.end;"
    "v.x=v.sa*v.rad;"
    "v.y=v.ca*v.rad-.43*v.end*v.end;"
    "v.z=-.41*v.s+.87*v.end;"
    "v.turn=v.sa*(23+157*v.s);"
    "v.frame=(v.u<0.17?0:(v.u<0.29?1:(v.u<0.62?2:(v.u<0.79?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.03):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:rewind_shard",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/rewind_shard"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.723
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 14
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": 1.57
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
                    "texture_height": 50,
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
