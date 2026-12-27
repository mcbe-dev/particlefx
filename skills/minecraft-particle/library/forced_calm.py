"""깊은 한숨 · 한쪽 입가에서 길게 나온 숨이 꼬리를 아래로 말며 커다란 한숨 모양으로 남았다가 속부터 비어 갑니다."""
from pixels import sprite, strip

TAGS = ['cloud']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.82}
SECONDS = 3.64
COLORS = {'a': '45425e', 'b': '686686', 'c': '8c9bb3', 'd': 'b8c5ce', 'e': 'e5f3f0'}
TILES = [
    (4, 5, """
edc
cba
"""),
    (2, 4, """
..eedcc
edcccb.
.bbb...
"""),
    (1, 4, """
.eedddcc.
eeedcccbb
dc.....b.
.ba......
"""),
    (1, 3, """
..eeeddd..
.eedccccc.
edc......b
dc..ee...b
.dc..d...
.bcccb....
"""),
    (1, 3, """
..eddd...
.dc......
dc.......
c..d..c..
.cc..b...
..bbb....
"""),
    (1, 4, """
.e..d....
d........
....b..c.
..c..b...
"""),
    (3, 5, """
e...b
..a..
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
    "v.d=1.482;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.x=.105+.684*v.e;"
    "v.y=1.433-.367*v.u*v.u;"
    "v.z=.304+.367*v.e;"
    "v.turn=21-31*v.u;"
    "v.frame=(v.u<0.11?0:(v.u<0.25?1:(v.u<0.41?2:(v.u<0.62?3:(v.u<0.75?4:(v.u<0.89?5:6))))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.043):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:forced_calm",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/forced_calm"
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
                "max_lifetime": 1.68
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
                    "texture_height": 84,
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
