"""울컥한 이마 · 관자놀이 한쪽에 붉은 핏대가 두 번 부풀고 두 번째 박동이 끝나며 짧은 금 네 가닥이 밖으로 튑니다."""
from pixels import sprite, strip

TAGS = ['burst']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.48}
SECONDS = 2.96
COLORS = {'a': '8b224a', 'b': 'cc3c58', 'c': 'ff7982', 'd': 'ffa687', 'e': 'ffe2a9'}
TILES = [
    (4, 4, """
c.b
.a.
b.b
"""),
    (2, 2, """
..c.c..
..b.b..
cb...bc
.......
cb...bc
..b.b..
..c.c..
"""),
    (1, 1, """
..cb.ab..
..cb.ab..
.cb...ab.
ab.....ba
.........
ab.....ba
.cb...ab.
..cb.ab..
..cb.ab..
"""),
    (1, 1, """
..ed.cd..
..dc.bc..
.dc...bc.
dc.....cd
.........
dc.....cd
.dc...bc.
..dc.bc..
..ed.cd..
"""),
    (3, 4, """
e....d
......
d....c
"""),
    (4, 5, """
c..b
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
    "v.d=1.14;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.x=-.238-.064*v.s;"
    "v.y=1.766+.067*v.s;"
    "v.z=0.258;"
    "v.turn=13+11*v.s;"
    "v.frame=v.u<.09?0:v.u<.18?2:v.u<.31?1:v.u<.43?0:v.u<.52?1:v.u<.66?3:v.u<.78?2:v.u<.9?4:5;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.85):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:vein_throb",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/vein_throb"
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
                "max_lifetime": 1.34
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
                    "texture_height": 72,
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
