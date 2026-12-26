"""유리 불기 · 대롱 끝에 맺힌 주홍빛 유리가 부풀고 속이 비치기 시작하며 가장자리부터 푸르게 식습니다."""
from pixels import sprite, strip

TAGS = ['icon', 'glow']
PREVIEW = {'width': 3.25, 'height': 3.15, 'focus_z': 0.0, 'body': False, 'floor': 1.08, 'every': 1.88}
SECONDS = 3.76
COLORS = {'a': '2b4466', 'b': '406b96', 'c': '68adce', 'd': '99e2e8', 'e': 'd4fcf8', 'f': 'ffffff', 'g': 'b84623', 'x': 'ef8131', 'y': 'ffd63b', 'z': 'fff3ac'}
TILES = [
    (4, 4, """
yxx
xgg
.g.
"""),
    (3, 4, """
.yyxx.
yzyxgg
zzyxxg
.xxgg.
"""),
    (2, 3, """
..yyxx..
.yzzxxg.
yz...xgg
y....agg
x...agg.
.ggggg..
"""),
    (1, 2, """
...ffyy...
.fed...xg.
ed......xg
e..f.....g
d.......ag
c.......ag
.b....agg.
..bbggg...
"""),
    (1, 2, """
...feee...
.fed...dc.
ed......dc
e..f.....b
d........b
c........b
.b......b.
..bbaabb..
"""),
    (2, 3, """
..ee....
.e....dc
d..f...b
........
.b....b.
..a...a.
"""),
    (2, 5, """
e.....d
..c..b.
"""),
    (4, 5, """
d..b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 12, 12)


UPDATE = (
    "v.t=v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(0);"
    "v.d=1.54;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.x=.08+.22*v.e;"
    "v.y=-.02-.14*v.e;"
    "v.z=0;"
    "v.turn=6*Math.sin(670*v.u);"
    "v.frame=(v.u<0.1?0:(v.u<0.18?1:(v.u<0.29?2:(v.u<0.5?3:(v.u<0.81?4:(v.u<0.93?5:(v.u<0.98?6:7)))))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:glass_blow",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/glass_blow"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.073
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 1
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": 1.74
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
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 12,
                    "texture_height": 96,
                    "uv": [
                        "v.flip<0?12:0",
                        "12*v.frame"
                    ],
                    "uv_size": [
                        "12*v.flip",
                        12
                    ]
                }
            }
        }
    }
}
