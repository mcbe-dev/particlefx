"""숙련 단계 상승 · 캐릭터의 양팔 바깥쪽을 따라 작은 갈매기표가 하나씩 위로 박히고 가장 높은 표식만 황금색으로 바뀝니다."""
from pixels import sprite, strip

TAGS = ['trail', 'glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.95}
SECONDS = 3.9
COLORS = {'a': '15514c', 'b': '1e8466', 'c': '23ba7d', 'd': '68ed99', 'e': 'd7ffaf', 'f': 'fffff6', 'g': 'ffd446', 'x': 'e58c20'}
TILES = [
    (2, 2, """
..d.
.cb.
.a..
"""),
    (1, 2, """
..ee..
.eddd.
dcbbcb
ba..ba
"""),
    (1, 2, """
..ff..
.efee.
edcced
db..bd
"""),
    (1, 2, """
..gg..
.gggg.
gxxxxg
xx..xx
"""),
    (1, 2, """
..e..
.c.c.
b...a
"""),
    (2, 3, """
e..c
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.81-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,5);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.time=v.t-(.11+.21*v.i);"
    "v.d=1.24-.12*v.i;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.x=v.hand*(.58+.13*(1-v.e));"
    "v.y=.62+.34*v.i+.32*v.e;"
    "v.z=0.08;"
    "v.turn=0;"
    "v.frame=v.u<.13?0:v.u<.36?1:v.u<.77?(v.i==2?3:2):v.u<.92?4:5;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.96):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:mastery_notch",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/mastery_notch"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.323
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 18
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.81-v.emitter_age"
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
            }
        }
    }
}
