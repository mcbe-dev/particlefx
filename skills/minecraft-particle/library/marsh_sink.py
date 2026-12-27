"""늪으로 침몰 · 가운데로 휩쓸린 진흙이 한 번 움푹 가라앉고 가장자리의 거품이 바깥쪽부터 터집니다."""
# Spawn at the exact surface impact coordinates.
from pixels import sprite, strip

TAGS = ['orbit', 'burst']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.07}
SECONDS = 4.14
COLORS = {'k': '211c2b', 'a': '49322d', 'b': '6b5733', 'c': '948543', 'd': 'bdc45e', 'e': 'e6db8b', 'f': 'f2f3ae'}
TILES = [
    (1, 3, """
.dcb.
cbbaa
"""),
    (1, 2, """
.edcc.
dcbbba
.baaa.
"""),
    (1, 2, """
.eedc.
dc..ba
bb..ba
.baa..
"""),
    (1, 3, """
.e..d
.c..b
"""),
    (2, 3, """
b..a
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.93-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,15);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.ca=Math.cos(v.a);"
    "v.time=v.t-(.09+.055*v.j);"
    "v.d=0.81;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.theta=v.a+153*v.u;"
    "v.rad=.79-.59*v.e;"
    "v.x=v.rad*Math.cos(v.theta);"
    "v.y=.13+.19*v.s*v.q;"
    "v.z=v.rad*Math.sin(v.theta);"
    "v.turn=v.ca*19*v.u;"
    "v.frame=(v.u<0.16?0:(v.u<0.39?1:(v.u<0.65?2:(v.u<0.84?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.07-.21*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:marsh_sink",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/marsh_sink"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.823
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 48
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.93-v.emitter_age"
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
                    "texture_height": 40,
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
