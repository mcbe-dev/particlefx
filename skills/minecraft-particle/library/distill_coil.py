"""냉각관 응축 · 냉각관 꼭대기에서 희뿌연 증기가 타래를 따라 내려오며 푸른 액체로 뭉쳐 아래로 똑똑 떨어집니다."""
from pixels import sprite, strip

TAGS = ['orbit', 'drift']
PREVIEW = {'width': 3.25, 'height': 3.15, 'focus_z': 0.0, 'body': False, 'floor': 1.35, 'every': 2.63}
SECONDS = 5.26
COLORS = {'a': '2b4466', 'b': '406b96', 'c': '68adce', 'd': '99e2e8', 'e': 'd4fcf8'}
TILES = [
    (2, 2, """
.ee.
eddd
.dc.
"""),
    (1, 2, """
..e..
de.dd
d.bcb
.cc..
"""),
    (2, 2, """
.ede
d..c
.bb.
"""),
    (2, 2, """
dc.
ecb
.ba
"""),
    (2, 2, """
.d.
dec
.bb
"""),
    (3, 3, """
dc
cb
"""),
    (3, 3, """
b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.49-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,3);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(.08+.235*v.j);"
    "v.d=1.44;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.r=.27*Math.clamp((.79-v.u)*8,0,1);"
    "v.b=Math.min(.79,v.u)*922;"
    "v.x=v.r*Math.cos(v.b);"
    "v.y=0-.91*v.u-.28*Math.max(0,(v.u-.78)/.22);"
    "v.z=v.r*Math.sin(v.b);"
    "v.turn=0;"
    "v.frame=(v.u<0.16?0:(v.u<0.28?1:(v.u<0.4?2:(v.u<0.64?3:(v.u<0.78?4:(v.u<0.92?5:6))))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:distill_coil",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/distill_coil"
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
                "max_lifetime": "2.49-v.emitter_age"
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
