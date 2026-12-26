"""리벳 고정 · 갑옷 가슴 앞에서 불에 달군 못 네 개가 안쪽으로 박히고 은빛 머리만 남았다가 식습니다."""
from pixels import sprite, strip

TAGS = ['burst', 'glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.74}
SECONDS = 3.48
COLORS = {'a': '45425e', 'b': '686686', 'c': '8c9bb3', 'd': 'b8c5ce', 'e': 'e5f3f0', 'f': 'fffdf0', 'g': 'f77838', 'x': 'ffd46b'}
TILES = [
    (1, 2, """
..xx.
.xgg.
.ga..
aa...
"""),
    (2, 2, """
.xx.
xgga
.ga.
.a..
"""),
    (2, 2, """
.eg.
exgb
.bba
"""),
    (1, 1, """
..e..
.feba
eedbc
.cba.
..b..
"""),
    (2, 2, """
.ed.
edcb
.cba
"""),
    (2, 3, """
.dc
ca.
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
    "v.birth=1.6-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,3);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.time=v.t-(.14+.16*v.j);"
    "v.d=0.8;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.r=1-Math.min(1,v.u/.32);"
    "v.x=v.hand*(.125+.52*v.r);"
    "v.y=1.17-.24*v.i+.29*v.r;"
    "v.z=.19+.62*v.r;"
    "v.turn=0;"
    "v.frame=(v.u<0.13?0:(v.u<0.26?1:(v.u<0.34?2:(v.u<0.43?3:(v.u<0.73?4:(v.u<0.9?5:6))))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.72):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:rivet_set",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/rivet_set"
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
                "max_lifetime": "1.6-v.emitter_age"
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
