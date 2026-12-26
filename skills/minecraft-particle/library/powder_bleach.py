"""가루독 씻기 · 몸 표면의 노란 포자가 위에서 아래로 맑은 물방울로 바뀌며 발밑에 떨어집니다."""
# Spawn at the receiving entity’s feet. Supply its facing as variable.yaw.
from pixels import sprite, strip

TAGS = ['drift', 'burst']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.19}
SECONDS = 4.38
COLORS = {'k': '202435', 'a': '41502b', 'b': '54873a', 'c': '8cbf40', 'd': 'dce860', 'e': 'fff1a8', 'f': 'fffff5', 'g': '3773b3', 'x': '58cded', 'y': 'f4ffff'}
TILES = [
    (2, 2, """
.dc.
dcba
.ba.
"""),
    (1, 2, """
.eed.
dcba
gba.
"""),
    (2, 2, """
.yx.
xgg
.g.
"""),
    (2, 2, """
.x.
xg.
g..
"""),
    (1, 3, """
.x..g
gg.a.
"""),
    (3, 3, """
g
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.05-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,11);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.ca=Math.cos(v.a);"
    "v.sa=Math.sin(v.a);"
    "v.time=v.t-(.09+.071*v.j);"
    "v.d=0.86;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.fall=Math.clamp((v.u-.29)/.43,0,1);"
    "v.x=.43*v.sa;"
    "v.y= .13+(1.16-.061*v.j)*(1-v.fall);"
    "v.z=.35*v.ca;"
    "v.turn=0;"
    "v.frame=(v.u<0.17?0:(v.u<0.28?1:(v.u<0.51?2:(v.u<0.72?3:(v.u<0.88?4:5)))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(.73+.16*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:powder_bleach",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/powder_bleach"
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
                "max_lifetime": "2.05-v.emitter_age"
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
                    "texture_height": 48,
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
