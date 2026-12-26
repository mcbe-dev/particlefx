"""엉킨 실타래 · 긴 녹색 실가닥들이 전방 한 점을 빠르게 감아 묶고 매듭이 점점 아래로 풀립니다."""
from pixels import sprite, strip

TAGS = ['orbit', 'structure']
PREVIEW = {'width': 4.22, 'height': 3.85, 'focus_z': 0.99, 'body': True, 'floor': 0, 'every': 2.22}
SECONDS = 4.44
COLORS = {'k': '202435', 'a': '41502b', 'b': '54873a', 'c': '8cbf40', 'd': 'dce860', 'e': 'fff1a8', 'f': 'fffff5'}
TILES = [
    (1, 3, """
....d..
...edc.
.edb.aa
ba.....
"""),
    (2, 3, """
..eed.
.dcbbc
db..ba
aa..aa
"""),
    (2, 3, """
.ddc.
edcca
bcbba
.baa.
"""),
    (2, 4, """
.b.a..
...ab.
"""),
    (4, 4, """
.a
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.08-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,8);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.sa=Math.sin(v.a);"
    "v.time=v.t-(.09+.079*v.j);"
    "v.d=1.07;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.l=1-v.u;"
    "v.theta=v.a+368*v.e;"
    "v.end=Math.max(0,2.49*v.u-1.49);"
    "v.radius=.84*v.l*v.l+.15+.37*v.end;"
    "v.x=v.radius*Math.sin(v.theta);"
    "v.y=1.13+v.radius*Math.cos(v.theta)-.67*v.end*v.end;"
    "v.z=1.77+.23*v.sa*v.l;"
    "v.turn=v.theta+26;"
    "v.frame=(v.u<0.17?0:(v.u<0.43?1:(v.u<0.68?2:(v.u<0.81?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.03):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:tangle_dart",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/tangle_dart"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.473
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 27
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.08-v.emitter_age"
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
                    "texture_height": 50,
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
