"""타르 실끈 · 신발을 들어 올린 자리에 검은 타르 가닥이 길게 늘어났다가 끊어져 바닥으로 되감깁니다."""
from pixels import sprite, strip

TAGS = ['structure']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 1.61}
SECONDS = 3.22
COLORS = {'k': '111222', 'a': '212137', 'b': '393447', 'c': '504757', 'd': '685967', 'e': '9a8388', 'f': 'e9d6bb'}
TILES = [
    (2, 7, """
.bcb.
ccak.
"""),
    (3, 6, """
.ca.
.cb.
bcaa
"""),
    (3, 3, """
.bb.
.cb.
.ba.
.ca.
.ka.
bbaa
"""),
    (3, 2, """
.c.
.b.
.a.
...
.a.
.k.
baa
"""),
    (3, 6, """
.b..
...a
bkka
"""),
    (3, 8, """
b..a
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=1.49-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,3);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.08+.073*v.j);"
    "v.d=1.01+.09*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=.14*v.hand;"
    "v.y=.014+0.25*(1.04+.21*v.r);"
    "v.z=.16-.32*v.i;"
    "v.turn=0;"
    "v.frame=(v.u<0.12?0:(v.u<0.26?1:(v.u<0.58?2:(v.u<0.71?3:(v.u<0.85?4:5)))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.04+.21*v.r):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:heel_tar",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/heel_tar"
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
                "max_lifetime": "1.49-v.emitter_age"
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
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 10,
                    "texture_height": 60,
                    "uv": [
                        "v.flip<0?10:0",
                        "10*v.frame"
                    ],
                    "uv_size": [
                        "10*v.flip",
                        10
                    ]
                }
            },
            "minecraft:particle_appearance_lighting": {}
        }
    }
}
