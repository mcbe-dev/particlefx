"""맞물림 돌파 · 엇갈려 놓인 황동 톱니가 발 앞부터 차례로 맞물리고 지나간 길은 가운데부터 풀립니다."""
from pixels import sprite, strip

TAGS = ['trail', 'structure']
PREVIEW = {'width': 6.25, 'height': 3.85, 'focus_z': 1.97, 'body': True, 'floor': 0, 'every': 1.97}
SECONDS = 3.94
COLORS = {'k': '3e2427', 'a': '754132', 'b': 'ae6231', 'c': 'de933c', 'd': 'fac855', 'e': 'fff3a0', 'f': 'ffffff'}
TILES = [
    (1, 1, """
........
........
........
........
e.......
dc......
ccb.....
baa.....
"""),
    (1, 1, """
........
...e....
..edd...
.edccb..
edccbaa.
dccbaaa.
ccbaa...
baa.....
"""),
    (1, 1, """
....ef..
...edda.
..eddca.
.edccba.
edccbaa.
dccbaaa.
ccbaa...
baa.....
"""),
    (1, 1, """
....ef..
...edda.
..eddca.
.edccba.
.dccbaa.
.ccbaaa.
.cbaa...
.aa.....
"""),
    (1, 1, """
....ef..
...edd..
..eddc..
..dccb..
..ccba..
..cbaa..
..baa...
..a.....
"""),
    (1, 1, """
....e...
...ed...
...dd...
...cc...
...cb...
...ba...
...aa...
........
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=1.83-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,13);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.time=v.t-(.11+.123*v.i+.055*Math.mod(v.j,2));"
    "v.d=0.69;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.x=v.hand*(.61-.44*Math.min(1,2.9*v.e)+.26*Math.max(0,4*v.u-3));"
    "v.y=.036+.007*v.hand;"
    "v.z=.91+.23*v.j;"
    "v.turn=(0)-(v.yaw??0);"
    "v.frame=(v.u<0.07?0:(v.u<0.15?1:(v.u<0.66?2:(v.u<0.78?3:(v.u<0.91?4:5)))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:zipper_dash",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/zipper_dash"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.723
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 42
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.83-v.emitter_age"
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
                "facing_camera_mode": "direction_z",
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
                },
                "direction": {
                    "mode": "custom",
                    "custom_direction": [
                        0,
                        -1,
                        0
                    ]
                }
            }
        }
    }
}
