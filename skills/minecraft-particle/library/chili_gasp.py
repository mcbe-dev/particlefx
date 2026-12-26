"""매운맛에 깜짝 · 매운 음식을 삼키자 두 볼이 달아오르고 입에서 짧은 불길이 터졌다가 연기 몇 점으로 변합니다."""
from pixels import sprite, strip

TAGS = ['burst', 'cloud']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.96}
SECONDS = 3.92
COLORS = {'a': '7f1c2e', 'b': 'd53822', 'c': 'ff7929', 'd': 'ffc43e', 'e': 'ffffa2', 'f': 'ffffff', 'g': '96828a', 'x': 'ccbec2'}
TILES = [
    (3, 3, """
cb
ba
"""),
    (2, 3, """
ccd
bbb
"""),
    (2, 3, """
edc
cbb
"""),
    (2, 2, """
..e.
.ede
dfdb
.cb.
"""),
    (1, 2, """
.e.d.
eddcb
dbcba
.bba.
"""),
    (2, 2, """
.xxg
xgg.
.g..
"""),
    (2, 3, """
x..g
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
    "v.birth=1.82-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,7);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(v.j<2?.12:.31+.072*v.j);"
    "v.d=v.j<2?.88:.73;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.j<2?v.hand*.17:.18*v.hand*v.u*v.q;"
    "v.y=v.j<2?1.52:1.48+.48*v.u*v.u-.13*v.s;"
    "v.z=v.j<2?.25:.32+1.03*v.e;"
    "v.turn=v.j<2?0:43*v.hand*v.u;"
    "v.frame=v.j<2?(v.u<.16?0:v.u<.74?1:7):v.u<.12?2:v.u<.33?3:v.u<.48?4:v.u<.71?5:v.u<.89?6:7;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(v.j<2?.62:.69+.26*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:chili_gasp",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/chili_gasp"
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
                "max_lifetime": "1.82-v.emitter_age"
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
                    "texture_height": 64,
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
