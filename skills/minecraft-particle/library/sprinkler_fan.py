"""회전 살수 · 바닥에서 솟은 물줄기가 한 바퀴 돌면서 부채처럼 여러 갈래로 퍼지고 내려앉습니다."""
from pixels import sprite, strip

TAGS = ['drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.27}
SECONDS = 4.54
COLORS = {'k': '172f58', 'a': '216298', 'b': '308ec2', 'c': '51c1df', 'd': '8ae4f0', 'e': 'bff8fa', 'f': 'f3ffff'}
TILES = [
    (2, 3, """
.e.
.dc
"""),
    (2, 2, """
.f.
.e.
.b.
"""),
    (2, 3, """
.ed.
.dc.
"""),
    (1, 3, """
d..e.
.cbab
"""),
    (1, 3, """
d...b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.15-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,17);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.11+.053*v.j);"
    "v.d=.77+.13*v.r;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.flight=Math.min(1,v.u/.78);"
    "v.dist=(.87+.46*v.r)*v.flight;"
    "v.x=v.dist*Math.cos(v.j*20);"
    "v.y=.081+(.51+.36*v.q)*4*v.flight*(1-v.flight);"
    "v.z=v.dist*Math.sin(v.j*20);"
    "v.turn=31*Math.sin(v.j*20)*Math.sin(180*v.flight);"
    "v.frame=(v.u<0.11?0:(v.u<0.46?1:(v.u<0.78?2:(v.u<0.9?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.74+.21*v.r):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:sprinkler_fan",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/sprinkler_fan"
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
                "max_lifetime": "2.15-v.emitter_age"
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
