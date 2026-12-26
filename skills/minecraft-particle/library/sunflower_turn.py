"""해바라기 나침반 · 해바라기 세 송이가 한쪽으로 고개를 돌렸다가 차례로 꽃잎을 떨굽니다."""
from pixels import sprite, strip

TAGS = ['structure']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.97}
SECONDS = 5.94
COLORS = {'k': '1b3026', 'a': '355223', 'b': '588326', 'c': '83ad31', 'd': 'abcf40', 'e': 'd8ed6c', 'f': 'f9ffa6', 'g': 'c18021', 'x': 'ffd032', 'y': 'fff694', 'z': '4e261b'}
TILES = [
    (2, 6, """
..d..
.bb..
..a..
"""),
    (2, 4, """
..b..
.dca.
..a.d
b.aba
.aa..
"""),
    (1, 1, """
..xyx..
.xyggx.
.xgzggx
.xxggx.
..cxb..
.c.b.c.
..cba..
...a...
"""),
    (1, 1, """
...xy..
..xggx.
..xgzxx
..xggx.
..cx...
.c.b.c.
..cba..
...a...
"""),
    (2, 2, """
...gx.
...gx.
...gx.
...ba.
.c.b.c
..cba.
...a..
"""),
    (2, 4, """
.x...x
..c...
x..b..
.cba..
..a...
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.85-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,2);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.08+.23*v.j);"
    "v.d=1.91+.14*v.r;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=-.62+.62*v.j;"
    "v.y=.014+0.25*(1.16+.23*v.q);"
    "v.z=.28*Math.cos(v.a);"
    "v.turn=0;"
    "v.frame=(v.u<0.11?0:(v.u<0.2?1:(v.u<0.48?2:(v.u<0.61?3:(v.u<0.84?4:5)))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.16+.23*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:sunflower_turn",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/sunflower_turn"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.173
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 9
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.85-v.emitter_age"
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
            },
            "minecraft:particle_appearance_lighting": {}
        }
    }
}
