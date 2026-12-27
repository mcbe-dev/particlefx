"""벌어지는 화구 · 붉게 달아오른 검은 바닥이 안쪽부터 찢어집니다. 나뉜 바위 틈 아래로 용암이 넘실거립니다."""
from pixels import sprite, strip

TAGS = ['glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.51}
SECONDS = 5.02
COLORS = {'k': '35192a', 'a': '75202b', 'b': 'b03826', 'c': 'dc5423', 'd': 'f99c20', 'e': 'ffe064', 'f': 'fff6bb', 'g': '3c303c', 'x': '615059'}
TILES = [
    (1, 1, """
..........
..........
....a.....
...abdc...
...bced...
...dfef...
..........
..........
..........
"""),
    (1, 1, """
..........
....ga....
..ggabca..
..aabdcb..
..abcedd..
..bdfefd..
..deffdd..
....cb....
..........
"""),
    (1, 1, """
...xxg....
..xggagg..
.gggabcaa.
.gaabdcbb.
.aabceddd.
.gbdfefdc.
.cdeffddb.
..edcbbb..
..........
"""),
    (1, 1, """
...xxgxg..
.xxggagggg
xgggabcaag
xgaabdcbbc
gaabcedddd
ggbdfefdcc
bcdeffddb.
cdedcbbb..
.bbb......
"""),
    (1, 1, """
...xxgxg..
.xxg.agggg
xgg....aag
xg......bc
ga......dd
gg......cc
bcd....db.
cdedcbbb..
.bbb......
"""),
    (1, 1, """
.......g..
.x......gg
x........g
x........c
g........d
g........c
b.........
cd........
.bb.......
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 12, 12)


UPDATE = (
    "v.birth=2.39-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,3);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.137+.103*v.j);"
    "v.d=1.79+.063*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.x=v.hand*(.269+.176*v.e);"
    "v.y=.022+.001*v.j;"
    "v.z=(1-2*v.i)*(.26+.14*v.e);"
    "v.turn=90-v.h+90*v.j+17*v.e;"
    "v.frame=(v.u<0.12?0:(v.u<0.26?1:(v.u<0.41?2:(v.u<0.71?3:(v.u<0.89?4:5)))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.52):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:basalt_pit",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/basalt_pit"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.223
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 12
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.39-v.emitter_age"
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
                    "0.375*v.size",
                    "0.375*v.size"
                ],
                "facing_camera_mode": "direction_z",
                "uv": {
                    "texture_width": 12,
                    "texture_height": 72,
                    "uv": [
                        "v.flip<0?12:0",
                        "12*v.frame"
                    ],
                    "uv_size": [
                        "12*v.flip",
                        12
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
