"""은하 치맛자락 · 허리를 감싼 푸른 띠가 한 바퀴 휘돌아 발목으로 넓어지며 별이 박힌 보랏빛 자락으로 흩어집니다."""
from pixels import sprite, strip

TAGS = ['orbit', 'drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.491}
SECONDS = 4.982
COLORS = {'a': '4d3069', 'b': '814ea2', 'c': 'b068d5', 'd': 'df99f0', 'e': 'ffcdee', 'g': '80d7fa', 'x': '488de2', 'y': 'ffedab'}
TILES = [
    (2, 4, """
ggxxg
cccbb
"""),
    (2, 3, """
.ggggx
cexyxc
.dcccb
..babb
"""),
    (1, 2, """
.gxgxc.
gxcddcc
ccccbyb
.bbbbba
..bbaa.
"""),
    (1, 2, """
..dcd..
.cybbbc
bbbacab
.a.ab..
.a..b..
"""),
    (2, 3, """
d..c.b
..y...
.b..a.
"""),
    (2, 4, """
y...b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.351-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,11);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(.117+.083*v.j);"
    "v.d=1.089;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.b=51*v.j+276*v.u;"
    "v.r=.319+.476*v.e;"
    "v.x=v.r*Math.cos(v.b);"
    "v.y=.889-.603*v.e+.064*Math.sin(v.b*2);"
    "v.z=v.r*Math.sin(v.b);"
    "v.turn=19*Math.sin(v.b);"
    "v.frame=(v.u<0.11?0:(v.u<0.27?1:(v.u<0.51?2:(v.u<0.73?3:(v.u<0.86?4:5)))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.153):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:galaxy_skirt",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/galaxy_skirt"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.623
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 36
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.351-v.emitter_age"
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
