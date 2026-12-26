"""젖은 옷단 · 물에서 나왔을 때 어깨와 소매 끝에 맺힌 물방울이 차례로 떨어져 발치에 작게 튑니다."""
from pixels import sprite, strip

TAGS = ['drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.39}
SECONDS = 4.78
COLORS = {'k': '172f58', 'a': '216298', 'b': '308ec2', 'c': '51c1df', 'd': '8ae4f0', 'e': 'bff8fa', 'f': 'f3ffff'}
TILES = [
    (2, 3, """
.dd.
.b..
"""),
    (2, 2, """
.fe.
.db.
.cc.
"""),
    (2, 2, """
.e.
edb
.b.
"""),
    (1, 3, """
e..d.
.edbb
"""),
    (1, 3, """
d..c.
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.27-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,9);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.08+.096*v.j);"
    "v.d=1.11+.07*v.r;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.fall=Math.clamp((v.u-.29)/.49,0,1);"
    "v.x=v.hand*(.34+.123*v.q+.14*v.fall);"
    "v.y=.07+(v.j<4?1.27:.68)*(1-v.fall*v.fall);"
    "v.z=.21*Math.cos(v.a)+.17*v.fall;"
    "v.turn=0;"
    "v.frame=(v.u<0.28?0:(v.u<0.51?1:(v.u<0.78?2:(v.u<0.9?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.63):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:wet_hem",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/wet_hem"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.523
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 30
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.27-v.emitter_age"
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
            },
            "minecraft:particle_appearance_lighting": {}
        }
    }
}
