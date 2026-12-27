"""차원 사슴 도약 · 네 발이 딛던 자리에서 보랏빛 가루가 몸 안쪽으로 감기며 사라지고 앞쪽에서 다시 흩어집니다."""
# Spawn at the exact surface impact coordinates.
from pixels import sprite, strip

TAGS = ['glow', 'trail']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.18}
SECONDS = 4.36
COLORS = {'k': '211736', 'a': '452b71', 'b': '6652a1', 'c': '9072d2', 'd': 'b3a2ff', 'e': 'deccff', 'f': 'fdf6ff'}
TILES = [
    (1, 3, """
.fedc.
dcbaa
"""),
    (1, 3, """
.eefed
edcbaa
"""),
    (2, 3, """
.dc.
ba.
"""),
    (2, 3, """
d..b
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
    "v.birth=2.04-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,15);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.a=137.51*v.j;"
    "v.sa=Math.sin(v.a);"
    "v.time=v.t-(.13+.109*v.i);"
    "v.d=0.97;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.shift=Math.clamp((v.u-.41)/.23,0,1);"
    "v.x=v.hand*(.39-.31*v.s+.28*v.e);"
    "v.y= .17+.79*v.s+.11*v.sa*v.s;"
    "v.z=-.79+.27*v.i+.46*v.shift;"
    "v.turn=v.hand*(19+113*v.e);"
    "v.frame=v.u<.22?0:(v.u<.39?1:(v.u<.61?2:(v.u<.79?3:4)));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.17-.69*v.s*v.s*v.s):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:blink_stag",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/blink_stag"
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
                "max_lifetime": "2.04-v.emitter_age"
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
