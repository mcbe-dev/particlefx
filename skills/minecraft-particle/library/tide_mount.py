"""해마의 잠수 · 수면에 남은 물이 양옆에서 둥글게 말려들며 기포 무리가 중앙에서 보글보글 솟습니다."""
# Spawn at the exact surface impact coordinates.
from pixels import sprite, strip

TAGS = ['cloud', 'trail']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.13}
SECONDS = 4.26
COLORS = {'k': '182644', 'a': '285078', 'b': '287ea7', 'c': '27bed0', 'd': '72eef1', 'e': 'c5fbfc', 'f': 'f8ffff'}
TILES = [
    (1, 3, """
.edc.
dcbaa
"""),
    (1, 3, """
.feed.
edccba
"""),
    (1, 2, """
.efe.
d..c
.ba.
"""),
    (1, 3, """
.e..c
d..b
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
    "v.birth=1.99-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,17);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.ca=Math.cos(v.a);"
    "v.sa=Math.sin(v.a);"
    "v.time=v.t-(.15+.104*v.i);"
    "v.d=0.84;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.rise=Math.clamp((v.t-.81)/.62,0,1);"
    "v.x=v.hand*(.91-.86*v.e);"
    "v.y= .181+.56*v.s+.54*v.rise;"
    "v.z=.27*v.sa+.37*v.ca*v.s;"
    "v.turn=v.hand*(56-113*v.e);"
    "v.frame=(v.u<0.17?0:(v.u<0.36?1:(v.u<0.52?2:(v.u<0.76?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.13+.18*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:tide_mount",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/tide_mount"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.923
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 54
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.99-v.emitter_age"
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
