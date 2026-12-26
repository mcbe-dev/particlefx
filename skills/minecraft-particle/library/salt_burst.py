"""염결정 박리 · 뿌연 결정이 전방에서 층층이 겹쳐졌다가 얇은 껍질부터 벗겨져 위로 날립니다."""
from pixels import sprite, strip

TAGS = ['drift', 'burst']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.79, 'body': True, 'floor': 0, 'every': 2.18}
SECONDS = 4.36
COLORS = {'k': '182644', 'a': '285078', 'b': '287ea7', 'c': '27bed0', 'd': '72eef1', 'e': 'c5fbfc', 'f': 'f8ffff'}
TILES = [
    (2, 3, """
.eed.
edcca
dcba.
"""),
    (1, 2, """
...eed.
.efeddb
ee..cba
da..aba
.baaa..
"""),
    (1, 3, """
..eddc.
.ed..ba
cc....a
ba....a
"""),
    (2, 3, """
.ed...
c....a
.a....
"""),
    (3, 4, """
.c.a
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.04-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,9);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.ca=Math.cos(v.a);"
    "v.sa=Math.sin(v.a);"
    "v.time=v.t-(.08+.056*v.j);"
    "v.d=.92+.23*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.lift=Math.max(0,1.74*v.u-.74);"
    "v.x=.18*v.ca*(1+3*v.lift);"
    "v.y=1.03+.21*v.sa+.86*v.lift;"
    "v.z=1.27+.18*v.sa+.18*v.lift;"
    "v.turn=v.a+111*v.lift;"
    "v.frame=(v.u<0.15?0:(v.u<0.43?1:(v.u<0.61?2:(v.u<0.84?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.04+.21*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:salt_burst",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/salt_burst"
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
                    "0.3125*v.size",
                    "0.3125*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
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
                }
            }
        }
    }
}
