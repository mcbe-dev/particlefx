"""횡풍 밀치기 · 넓은 회오리의 마디가 왼쪽에서부터 전방을 가로질러 차례로 오른쪽으로 넘어갑니다."""
from pixels import sprite, strip

TAGS = ['cloud', 'trail']
PREVIEW = {'width': 4.31, 'height': 3.85, 'focus_z': 1.04, 'body': True, 'floor': 0, 'every': 1.84}
SECONDS = 3.68
COLORS = {'k': '182644', 'a': '285078', 'b': '287ea7', 'c': '27bed0', 'd': '72eef1', 'e': 'c5fbfc', 'f': 'f8ffff'}
TILES = [
    (1, 3, """
...........
.ef........
ee.........
dc.........
cb.........
.b.........
..c........
...........
"""),
    (1, 3, """
...eeed....
.efde......
ee.........
dc..eec....
cb.ecdb....
.b.d.b.....
..c........
....b......
"""),
    (1, 3, """
...eeedcc..
.efde...cb.
ee.....a.c.
dc..eec....
cb.ecdb....
.b.d.b.....
..c........
....b......
"""),
    (1, 3, """
...eeedcc..
..fde...cb.
.......a.c.
....eec....
...ecdb....
...d.b.....
..c........
....b......
"""),
    (1, 3, """
......dcc..
........cb.
.......a.c.
......c....
......b....
...........
...........
...........
"""),
    (1, 3, """
...........
.........b.
.........c.
...........
...........
...........
...........
...........
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 14, 14)


UPDATE = (
    "v.birth=1.7-v.particle_lifetime;"
    "v.id=Math.clamp(Math.floor(v.birth*20-0.001),0,13);"
    "v.j=Math.floor(v.id/2);"
    "v.side=1-2*Math.mod(v.id,2);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.ca=Math.cos(v.a);"
    "v.sa=Math.sin(v.a);"
    "v.time=v.t-(.12+.11*v.j);"
    "v.d=0.67;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=-1.36+.32*v.j+.91*v.e;"
    "v.y=.52+.28*v.sa+.66*v.s;"
    "v.z=1.79+.26*v.ca;"
    "v.turn=-240*v.u;"
    "v.frame=(v.u<0.08?0:(v.u<0.21?1:(v.u<0.58?2:(v.u<0.74?3:(v.u<0.88?4:5)))));"
    "v.flip=v.side;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.28-.39*v.q):0;"
    "v.axis=v.h-90+(13);"
    "v.pitch=12;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:crosswind_shunt",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/crosswind_shunt"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.71
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 42
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.7-v.emitter_age"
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
                "rotation": "v.turn*v.side"
            },
            "minecraft:particle_appearance_billboard": {
                "size": [
                    "0.4375*v.size",
                    "0.4375*v.size"
                ],
                "facing_camera_mode": "direction_z",
                "uv": {
                    "texture_width": 14,
                    "texture_height": 84,
                    "uv": [
                        "v.flip<0?14:0",
                        "14*v.frame"
                    ],
                    "uv_size": [
                        "14*v.flip",
                        14
                    ]
                },
                "direction": {
                    "mode": "custom",
                    "custom_direction": [
                        "-v.side*Math.sin(v.axis)*Math.cos(v.pitch)",
                        "v.side*Math.sin(v.pitch)",
                        "v.side*Math.cos(v.axis)*Math.cos(v.pitch)"
                    ]
                }
            }
        }
    }
}
