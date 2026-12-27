"""용암 접촉 · 발목을 스친 용암이 굵은 방울로 늘어지다 끊어집니다. 바닥에 떨어지는 순간 한 번 더 튀며 검게 굳습니다."""
from pixels import sprite, strip

TAGS = ['burst']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.04}
SECONDS = 4.08
COLORS = {'k': '35192a', 'a': '75202b', 'b': 'b03826', 'c': 'dc5423', 'd': 'f99c20', 'e': 'ffe064', 'f': 'fff6bb', 'g': '4a3446', 'x': '715368'}
TILES = [
    (2, 3, """
eecb
dcca
"""),
    (1, 2, """
.fdd.
cedda
.cba.
"""),
    (2, 2, """
.eb.
.db.
..d.
..a.
"""),
    (2, 2, """
.db.
cgga
.xa.
"""),
    (2, 3, """
x..g
a..k
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.92-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,7);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.093+.086*v.j);"
    "v.d=1.09+.13*v.r;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.sink=Math.clamp((v.u-.23)/.33,0,1);"
    "v.jump=Math.clamp((v.u-.56)/.33,0,1);"
    "v.x=v.hand*(.245+.28*v.jump);"
    "v.y=.068+(.18+.21*v.q)*(1-v.sink*v.sink)+(.11+.138*v.r)*Math.sin(180*v.jump);"
    "v.z=.217*Math.cos(v.a)+.14*v.jump;"
    "v.turn=v.hand*77*v.jump;"
    "v.frame=(v.u<0.11?0:(v.u<0.29?1:(v.u<0.56?2:(v.u<0.79?3:4))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(.76+.18*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:magma_cuff",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/magma_cuff"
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
                "max_lifetime": "1.92-v.emitter_age"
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
