"""맥박 저주 · 가슴에 번진 검은 얼룩이 두 차례 보랏빛으로 갈라지고 작은 파편이 안으로 다시 빨려듭니다."""
# Spawn at the receiving entity’s feet. Supply its facing as variable.yaw.
from pixels import sprite, strip

TAGS = ['magic', 'burst']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.88}
SECONDS = 3.76
COLORS = {'k': '291831', 'a': '482650', 'b': '70408c', 'c': 'a85fd3', 'd': 'e985ed', 'e': 'fbc5ff', 'f': 'fffff4'}
TILES = [
    (2, 2, """
.ab.
akk
kka
"""),
    (1, 2, """
..cb.
baaka
akkk.
"""),
    (1, 2, """
.edb.
dakkc
akcba
.aaa.
"""),
    (1, 2, """
.e..c
ca..b
.a...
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
    "v.birth=1.74-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,7);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.ca=Math.cos(v.a);"
    "v.sa=Math.sin(v.a);"
    "v.time=v.t-(.12+.58*Math.floor(v.j/4)+.057*Math.mod(v.j,4));"
    "v.d=0.57;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.burst=Math.sin(180*v.u);"
    "v.x=.16*v.sa*v.burst;"
    "v.y=1.08+.16*v.ca*v.burst;"
    "v.z=.31+.16*v.burst;"
    "v.turn=v.sa*84*v.burst;"
    "v.frame=(v.u<0.15?0:(v.u<0.34?1:(v.u<0.49?2:(v.u<0.74?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.88+.17*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:hex_pulse",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/hex_pulse"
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
                "max_lifetime": "1.74-v.emitter_age"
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
