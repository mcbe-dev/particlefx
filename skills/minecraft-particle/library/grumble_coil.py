"""입 안의 투덜거림 · 턱 옆에서 끄적이듯 뒤엉킨 먹빛 실선이 점점 커지다 툭 풀어집니다."""
from pixels import sprite, strip

TAGS = ['trail']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.51}
SECONDS = 3.02
COLORS = {'a': '45425e', 'b': '686686', 'c': '8c9bb3'}
TILES = [
    (3, 4, """
cba
.aa
"""),
    (2, 3, """
..cb.
ba..a
.abc.
.ba..
"""),
    (1, 2, """
.cb.bba
b.aa..b
.ab.ab.
b.aab.a
.aba.a.
..baab.
"""),
    (1, 1, """
..cb.bab
cb.aab.b
a.aba.ba
.aa.ab..
aa.b.aaa
.abaa.a.
...baa..
"""),
    (1, 3, """
bbc..ba
..a.b..
.b...aa
a.b....
"""),
    (2, 4, """
..b..a
a...a.
"""),
    (3, 4, """
a.b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.t=v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(0);"
    "v.d=1.17;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.x=-.073-.556*v.e;"
    "v.y=1.44+.123*v.u+.042*Math.sin(v.u*1260);"
    "v.z=.312+.232*v.e;"
    "v.turn=18*Math.sin(1080*v.u);"
    "v.frame=(v.u<0.09?0:(v.u<0.21?1:(v.u<0.38?2:(v.u<0.68?3:(v.u<0.8?4:(v.u<0.93?5:6))))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.88):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:grumble_coil",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/grumble_coil"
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
                "max_lifetime": 1.37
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
                    "texture_height": 70,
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
