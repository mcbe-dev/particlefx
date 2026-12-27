"""더위에 흐르는 땀 · 관자놀이에 땀이 맺혀 턱선으로 흘러내리고 떨어지자마자 더운 공기 속에서 작아집니다."""
from pixels import sprite, strip

TAGS = ['drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.28}
SECONDS = 4.56
COLORS = {'k': '172f58', 'a': '216298', 'b': '308ec2', 'c': '51c1df', 'd': '8ae4f0', 'e': 'bff8fa', 'f': 'f3ffff'}
TILES = [
    (1, 2, """
.e.
.b.
"""),
    (1, 1, """
.fe.
edb.
.ca.
"""),
    (1, 1, """
.f.
ec.
.b.
"""),
    (1, 2, """
.d.
.c.
"""),
    (2, 2, """
c.
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 6, 6)


UPDATE = (
    "v.birth=2.16-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,3);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.096+.204*v.j);"
    "v.d=1.17+.08*v.r;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.cheek=Math.clamp((v.u-.23)/.37,0,1);"
    "v.fall=Math.clamp((v.u-.6)/.4,0,1);"
    "v.x=v.hand*(.263+.037*v.cheek+.108*v.fall);"
    "v.y=1.733-.267*v.cheek-.54*v.fall*v.fall;"
    "v.z=.116+.099*v.cheek;"
    "v.turn=0;"
    "v.frame=(v.u<0.15?0:(v.u<0.42?1:(v.u<0.67?2:(v.u<0.86?3:4))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.64):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:desert_sweat",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/desert_sweat"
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
                "max_lifetime": "2.16-v.emitter_age"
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
                    "0.1875*v.size",
                    "0.1875*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 6,
                    "texture_height": 30,
                    "uv": [
                        "v.flip<0?6:0",
                        "6*v.frame"
                    ],
                    "uv_size": [
                        "6*v.flip",
                        6
                    ]
                }
            },
            "minecraft:particle_appearance_lighting": {}
        }
    }
}
