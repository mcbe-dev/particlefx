"""바람개비 폭죽 · 손 높이의 한 점을 축으로 네 갈래 불꽃이 휘어 돌며 파랑과 노랑 소용돌이를 그립니다."""
from pixels import sprite, strip

TAGS = ['orbit', 'glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.04}
SECONDS = 4.08
COLORS = {'a': '77391f', 'b': 'b5651c', 'c': 'e69b23', 'd': 'ffd85b', 'e': 'fff6be', 'g': '6bcded', 'x': '5075b2'}
TILES = [
    (3, 4, """
edc
ccb
"""),
    (2, 3, """
..edd.
ed..cc
...bba
"""),
    (2, 3, """
..ggg.
gx..xx
...bba
"""),
    (1, 3, """
..eeed..
.dc..cbb
dc......
b.......
"""),
    (1, 3, """
..gggd..
.gx..cxx
gx......
b.......
"""),
    (2, 4, """
e..d..
..c..b
"""),
    (2, 4, """
g..d..
..x..b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=1.9-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,3);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(0.212);"
    "v.d=1.467;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.b=v.j*90+468*v.e;"
    "v.x=.802+.343*v.s*Math.cos(v.b);"
    "v.y=1.131+.343*v.s*Math.sin(v.b);"
    "v.z=0.208;"
    "v.turn=68-v.b;"
    "v.frame=v.u<.16?0:v.u<.31?1+Math.mod(v.j,2):v.u<.73?3+Math.mod(v.j,2):5+Math.mod(v.j,2);"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.127):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:pinwheel_spark",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/pinwheel_spark"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.223
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 12
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.9-v.emitter_age"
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
