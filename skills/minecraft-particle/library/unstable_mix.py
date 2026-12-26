"""약솥 과반응 · 솥 중앙에서 금빛 거품이 부풀어 터지고 솥 가장자리로 끈적한 보랏빛 방울이 튑니다."""
from pixels import sprite, strip

TAGS = ['burst', 'drift']
PREVIEW = {'width': 3.25, 'height': 3.15, 'focus_z': 0.0, 'body': False, 'floor': 0.81, 'every': 2.1}
SECONDS = 4.2
COLORS = {'a': '4d3069', 'b': '814ea2', 'c': 'b068d5', 'd': 'df99f0', 'e': 'ffcdee', 'g': 'e58428', 'x': 'f6c63b', 'y': 'fff3a8'}
TILES = [
    (3, 3, """
yxx
xgg
gaa
"""),
    (2, 3, """
.yxx.
yxggg
xggba
.gaa.
"""),
    (1, 2, """
..yyxx..
.yx..gg.
y.....gg
x.....ag
.ggaggc.
..bccb..
"""),
    (1, 3, """
y..e..x
..c..d.
g.....a
.b..c..
"""),
    (3, 3, """
.e.
dcb
.ba
"""),
    (4, 4, """
dc
bb
"""),
    (4, 4, """
d
b
"""),
    (4, 4, """
b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=1.96-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,9);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(v.j==0?.07:.52+.028*v.j);"
    "v.d=v.j==0?.59:.65+.31*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.j==0?0:(.44+.33*v.q)*v.e*Math.cos(v.a);"
    "v.y=v.j==0?.18*v.e:.14+.45*v.s-.68*v.u*v.u;"
    "v.z=v.j==0?0:(.44+.33*v.q)*v.e*Math.sin(v.a);"
    "v.turn=v.j==0?0:16*Math.sin(v.a);"
    "v.frame=v.j==0?(v.u<.34?0:v.u<.58?1:v.u<.82?2:3):v.u<.43?4:v.u<.78?5:v.u<.92?6:7;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(v.j==0?1.38:.79+.26*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:unstable_mix",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/unstable_mix"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.523
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 30
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.96-v.emitter_age"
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
                    "texture_height": 80,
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
