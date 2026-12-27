"""블랙아이스 경고 · 어두운 길 위로 비스듬한 흰 반사가 빠르게 지나가며 숨겨진 얼음의 폭을 보여 줍니다."""
from pixels import sprite, strip

TAGS = ['glow']
PREVIEW = {'width': 4.11, 'height': 3.85, 'focus_z': 0.92, 'body': True, 'floor': 0, 'every': 2.17}
SECONDS = 4.34
COLORS = {'k': '28364c', 'a': '3e5981', 'b': '567dab', 'c': '7db6dc', 'd': 'acd0e9', 'e': 'd8f4fa', 'f': 'f9ffff'}
TILES = [
    (2, 4, """
.bbaa.
aakkaa
"""),
    (1, 3, """
.dcbaa.
bbakka.
aakkaba
"""),
    (1, 3, """
.dfeaab
cfeabac
febaaad
eabbbaa
"""),
    (1, 3, """
dbbaafe
baabfee
abbedea
baaeba.
"""),
    (2, 3, """
..baa.
a..ka.
..b..b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.05-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,7);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.109+.173*v.i+.067*Math.mod(v.j,2));"
    "v.d=1.03+.06*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=.238*v.hand;"
    "v.y=.017+.001*v.j;"
    "v.z=.53+.41*v.i;"
    "v.turn=90-v.h;"
    "v.frame=(v.u<0.13?0:(v.u<0.29?1:(v.u<0.43?2:(v.u<0.54?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.44):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:black_ice_flash",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/black_ice_flash"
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
                "max_lifetime": "2.05-v.emitter_age"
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
                "facing_camera_mode": "direction_z",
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
                },
                "direction": {
                    "mode": "custom",
                    "custom_direction": [
                        0,
                        -1,
                        0
                    ]
                }
            }
        }
    }
}
