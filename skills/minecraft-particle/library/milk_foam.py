"""우유 거품 내기 · 우유 표면에 생긴 작은 소용돌이 안으로 흰 거품이 모여 한가운데 우뚝 솟았다가 가라앉습니다."""
from pixels import sprite, strip

TAGS = ['cloud', 'orbit']
PREVIEW = {'width': 3.25, 'height': 3.15, 'focus_z': 0.0, 'body': False, 'floor': 0.79, 'every': 2.14}
SECONDS = 4.28
COLORS = {'b': '9e6c42', 'c': 'c8985a', 'd': 'edc886', 'e': 'fff2c0', 'f': 'fffff8'}
TILES = [
    (3, 3, """
de
cd
"""),
    (2, 2, """
ee.
edd
.cc
"""),
    (1, 2, """
..fe.
.feed
edddc
.ccb.
"""),
    (1, 2, """
.fff.
efeed
eeddc
.dcd.
"""),
    (1, 2, """
.e..e
d..c.
.c..d
"""),
    (2, 3, """
e.c
"""),
    (3, 3, """
c
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.0-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,7);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.09+.073*v.j);"
    "v.d=1.51-.061*v.j;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.b=v.a+417*v.e;"
    "v.r=.38-.31*v.e;"
    "v.x=v.r*Math.cos(v.b);"
    "v.y=.062+.23*v.s*v.u+.036*v.q;"
    "v.z=v.r*Math.sin(v.b);"
    "v.turn=v.hand*14*v.s;"
    "v.frame=(v.u<0.12?0:(v.u<0.26?1:(v.u<0.46?2:(v.u<0.68?3:(v.u<0.82?4:(v.u<0.93?5:6))))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.64+.26*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:milk_foam",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/milk_foam"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.423
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 24
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.0-v.emitter_age"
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
                    "texture_height": 56,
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
