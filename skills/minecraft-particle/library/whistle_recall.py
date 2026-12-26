"""호루라기 호출 · 훈련사의 입 앞에서 짧은 호각 소리가 두 번 연달아 퍼지고 작은 발바닥 표시로 바뀝니다."""
from pixels import sprite, strip

TAGS = ['icon', 'trail']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.88}
SECONDS = 3.76
COLORS = {'b': '406b96', 'c': '68adce', 'd': '99e2e8', 'e': 'd4fcf8', 'g': 'f5b44e', 'x': 'ffe078'}
TILES = [
    (3, 3, """
..e.
.dc.
.d..
"""),
    (2, 2, """
..ed.
...dc
....b
...dc
..ed.
"""),
    (2, 2, """
...e..
....d.
.....c
.....c
....d.
...e..
"""),
    (1, 2, """
..x.x..
g.....g
...x...
..xgg..
.xgggg.
..ggg..
"""),
    (2, 3, """
.g...x
..x..
...g..
"""),
    (4, 4, """
g
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=1.74-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,4);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.time=v.t-(v.j<4?.09+.26*v.i:.74);"
    "v.d=v.j<4?.37:.71;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.j<4?v.hand*(.08+.46*v.e):0;"
    "v.y=v.j<4?1.51+.07*v.u:2.11+.14*v.s;"
    "v.z=v.j<4?.32+.53*v.e:.04;"
    "v.turn=0;"
    "v.frame=v.j<4?Math.min(2,Math.floor(3*v.u)):v.u<.64?3:v.u<.88?4:5;"
    "v.flip=v.j<4?-v.hand:1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:whistle_recall",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/whistle_recall"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.273
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 15
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.74-v.emitter_age"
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
