"""말문 막힘 · 머리 위에서 시작한 짧은 말풍선이 검은 실타래로 엉키다가 한 올씩 풀려 사라집니다."""
from pixels import sprite, strip

TAGS = ['icon']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.74}
SECONDS = 3.48
COLORS = {'k': '241f36', 'a': '45425e', 'b': '686686', 'c': '8c9bb3', 'd': 'b8c5ce', 'e': 'e5f3f0', 'f': 'fffdf0'}
TILES = [
    (4, 5, """
eee
dda
"""),
    (1, 2, """
..eeeed..
.effffcd.
dffbbffdb
defffffcb
.cdddecb.
..cecb...
..a......
"""),
    (1, 2, """
..eeeed..
.effffcd.
dffkakfdb
deakakfcb
.cdddecb.
..cecb...
..a......
"""),
    (1, 2, """
..eeeed..
.eabbacd.
dakkakadb
deakakacb
.bkaakcb.
..cecb...
..a......
"""),
    (2, 3, """
.abb..a.
ab..kkba
.aakbaba
ab.be.a.
.ba..a..
"""),
    (1, 4, """
a.....a..
..baa....
....bba.
"""),
    (3, 5, """
a...b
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
    "v.d=1.4;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.x=.037*Math.sin(930*v.u);"
    "v.y=2.17+.052*v.s;"
    "v.z=0;"
    "v.turn=v.u>.28?7*Math.sin(1790*v.u):0;"
    "v.frame=(v.u<0.09?0:(v.u<0.25?1:(v.u<0.41?2:(v.u<0.67?3:(v.u<0.78?4:(v.u<0.92?5:6))))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:mutter_knot",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/mutter_knot"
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
                "max_lifetime": 1.6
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
