"""후드 끝 빗물 · 후드 챙에 빗물이 맺혀 양쪽 끝으로 몰렸다가 볼 옆을 스치며 떨어집니다."""
from pixels import sprite, strip

TAGS = ['drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.56}
SECONDS = 5.12
COLORS = {'k': '172f58', 'a': '216298', 'b': '308ec2', 'c': '51c1df', 'd': '8ae4f0', 'e': 'bff8fa', 'f': 'f3ffff'}
TILES = [
    (2, 3, """
.de.
.b.
"""),
    (1, 3, """
.edc.
.cca.
"""),
    (2, 2, """
.ef.
.cb.
.b.
"""),
    (2, 2, """
.e.
db.
.a.
"""),
    (1, 3, """
d...c
.c..b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.44-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,5);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.11+.241*v.i);"
    "v.d=1.44+.08*v.r;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.rim=Math.min(1,v.u/.39);"
    "v.fall=Math.clamp((v.u-.43)/.44,0,1);"
    "v.x=v.hand*(.128+.206*v.rim+.077*v.fall);"
    "v.y=1.846-.071*v.rim-1.664*v.fall*v.fall;"
    "v.z=.226+.108*v.fall;"
    "v.turn=0;"
    "v.frame=v.u<.14?0:(v.u<.3?1:(v.u<.51?2:(v.u<.87?3:4)));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.54):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:hood_drip",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/hood_drip"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.323
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 18
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.44-v.emitter_age"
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
