"""목화 따기 · 갈색 껍질이 벌어져 솜뭉치가 빠져나오고 길게 늘어진 섬유가 가닥가닥 끊깁니다."""
from pixels import sprite, strip

TAGS = ['drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.31}
SECONDS = 4.62
COLORS = {'k': '261e26', 'a': '513327', 'b': '8a502d', 'c': 'bb7141', 'd': 'df9e5b', 'e': 'ffd595', 'f': 'fff3ce', 'g': 'c5bcab', 'x': 'e5e2dc', 'y': 'fffff7'}
TILES = [
    (1, 2, """
..ed.
cbab.
.ba..
"""),
    (1, 2, """
.yyxy.
yxxyyy
bgbagc
.baaa.
"""),
    (1, 1, """
.yyxy.
yxxyyy
.gggg.
c..g.c
.baaa.
"""),
    (1, 1, """
.yxy.
yxyxy
.gxg.
..g..
.x...
"""),
    (1, 2, """
.xy..
y.xg.
.g...
"""),
    (1, 3, """
.x..g
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.19-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,4);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.a=137.51*v.j;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.11+.14*v.j);"
    "v.d=1.31+.1*v.r;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.pull=Math.clamp((v.u-.3)/.7,0,1);"
    "v.x=v.hand*(.18+.17*v.i+.21*v.pull);"
    "v.y=.35+.98*v.pull;"
    "v.z=.21*Math.cos(v.a);"
    "v.turn=v.hand*29*v.pull;"
    "v.frame=(v.u<0.14?0:(v.u<0.29?1:(v.u<0.41?2:(v.u<0.71?3:(v.u<0.87?4:5)))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:cotton_pick",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/cotton_pick"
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
                "max_lifetime": "2.19-v.emitter_age"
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
                    "texture_height": 48,
                    "uv": [
                        "v.flip<0?8:0",
                        "8*v.frame"
                    ],
                    "uv_size": [
                        "8*v.flip",
                        8
                    ]
                }
            },
            "minecraft:particle_appearance_lighting": {}
        }
    }
}
