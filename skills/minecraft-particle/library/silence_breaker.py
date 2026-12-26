"""파열음 · 좁은 자주색 음파가 앞에서 한 번 크게 요동치며 위아래로 분리된 뒤 끊어집니다."""
from pixels import sprite, strip

TAGS = ['burst', 'magic']
PREVIEW = {'width': 4.06, 'height': 3.85, 'focus_z': 0.92, 'body': True, 'floor': 0, 'every': 1.94}
SECONDS = 3.88
COLORS = {'k': '291831', 'a': '482650', 'b': '70408c', 'c': 'a85fd3', 'd': 'e985ed', 'e': 'fbc5ff', 'f': 'fffff4'}
TILES = [
    (2, 2, """
.ed.
ecc.
.b.
"""),
    (1, 1, """
..e..
.edd.
.edc.
.ccb.
.ab..
"""),
    (2, 2, """
.dc.
cbc.
.a.
"""),
    (3, 3, """
.c
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.8-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,11);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.ca=Math.cos(v.a);"
    "v.sa=Math.sin(v.a);"
    "v.time=v.t-(.12+.111*v.i);"
    "v.d=0.81;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.x=-.61+.24*v.i;"
    "v.y=1.12+v.hand*(.07+(.34+.13*v.ca)*v.s*v.s);"
    "v.z=1.73+.13*v.sa*v.u;"
    "v.turn=v.hand*21*v.s;"
    "v.frame=(v.u<0.23?0:(v.u<0.57?1:(v.u<0.84?2:3)));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.03+.23*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:silence_breaker",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/silence_breaker"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.623
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 36
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.8-v.emitter_age"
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
                    "texture_height": 32,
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
