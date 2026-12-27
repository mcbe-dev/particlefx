"""콧구멍 연기 고리 · 콧등에서 묵직하게 튀어나온 검은 연기 두 가닥이 따로 둥근 고리를 그리며 아래로 쭉 늘어집니다."""
from pixels import sprite, strip

TAGS = ['cloud', 'drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.866}
SECONDS = 3.732
COLORS = {'k': '241f36', 'a': '45425e', 'b': '686686', 'c': '8c9bb3', 'g': 'f4803d'}
TILES = [
    (3, 4, """
gac
aba
"""),
    (2, 3, """
.cab.
bcgba
.aaa.
"""),
    (2, 2, """
.bbaa.
bb..ak
a....a
.a...a
..aka.
"""),
    (1, 1, """
..bbba..
.ba..aa.
ba....ak
a......k
a.....ka
.ak..aa.
..akka..
"""),
    (1, 2, """
.b...a.
c....aa
b......
.a...ka
..k....
"""),
    (2, 4, """
b...a.
..a..k
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=1.726-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,1);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.time=v.t-(.117+.169*v.j);"
    "v.d=1.137;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.x=v.hand*(.076+.371*v.e);"
    "v.y=1.539-.503*v.u;"
    "v.z=.282+.434*v.e;"
    "v.turn=v.hand*31*v.e;"
    "v.frame=(v.u<0.07?0:(v.u<0.19?1:(v.u<0.36?2:(v.u<0.63?3:(v.u<0.84?4:5)))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.913):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:dragon_smoke",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/dragon_smoke"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.123
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 6
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.726-v.emitter_age"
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
