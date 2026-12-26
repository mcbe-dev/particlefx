"""안개 소실 · 발목에 모인 잿빛 안개가 몸을 따라 어깨까지 순서대로 번진 뒤 바람에 옆으로 흩어집니다."""
# Spawn at the receiving entity’s feet. Supply its facing as variable.yaw.
from pixels import sprite, strip

TAGS = ['cloud', 'drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.23}
SECONDS = 4.46
COLORS = {'k': '2f3047', 'a': '484860', 'b': '686985', 'c': '8c91a1', 'd': 'a5b5c4', 'e': 'c1d8dc', 'f': 'dcf3f5'}
TILES = [
    (2, 3, """
.ed.
dca.
"""),
    (1, 2, """
..ee.
eddcc
dcba.
.ca..
"""),
    (1, 2, """
..ede.
dd..ec
ca..bb
.cba..
"""),
    (1, 3, """
.c..b.
a...a
"""),
    (3, 3, """
.b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.09-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,14);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.ca=Math.cos(v.a);"
    "v.sa=Math.sin(v.a);"
    "v.time=v.t-(.1+.063*v.j);"
    "v.d=.72+.17*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=.34*v.sa-.62*v.u*v.u;"
    "v.y=.21+.101*v.j+.23*v.u;"
    "v.z=.31*v.ca+.21*v.u;"
    "v.turn=v.sa*74*v.u;"
    "v.frame=(v.u<0.18?0:(v.u<0.34?1:(v.u<0.63?2:(v.u<0.81?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.11+.32*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:mist_unravel",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/mist_unravel"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.773
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 45
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.09-v.emitter_age"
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
