"""빙갑 쇄빙 · 명중점에서 갈라진 푸른 얼음이 회색 철편을 드러내며 가벼운 얼음과 무거운 금속으로 갈라집니다."""
# Spawn at the exact hit point. PREVIEW.floor gives the display height only.
from pixels import sprite, strip

TAGS = ['burst', 'drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 1.08, 'every': 1.29}
SECONDS = 2.58
COLORS = {'k': '152645', 'a': '283978', 'b': '3960b2', 'c': '448fea', 'd': '6adffd', 'e': 'c5fbff', 'f': 'ffffff', 'g': '767889', 'x': 'c6c7d0'}
TILES = [
    (1, 2, """
.efe.
edfdb
.cba.
"""),
    (1, 2, """
..ef.
edggc
bga..
"""),
    (2, 3, """
.edc
d..b
"""),
    (2, 2, """
.xg.
gga.
.aa.
"""),
    (2, 3, """
.d.
.b.
"""),
    (3, 3, """
a
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.j=v.particle_random_1*20;"
    "v.t=v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.ca=Math.cos(v.a);"
    "v.sa=Math.sin(v.a);"
    "v.r=v.particle_random_2;"
    "v.time=v.t-(0);"
    "v.d=.71+.23*v.r;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.sa*(.31+.44*v.q)*v.e;"
    "v.y=.31*v.s+v.ca*.17*v.e-(v.r<.46?.81:.21)*v.u*v.u;"
    "v.z=.21*v.ca*v.e;"
    "v.turn=v.ca*266*v.u;"
    "v.frame=v.u<.14?0:(v.u<.31?1:(v.u<.67?(v.r<.46?3:2):(v.u<.8?4:5)));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.74+.22*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:iron_frost_hit",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/iron_frost_hit"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.723
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 14
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": 1.15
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
