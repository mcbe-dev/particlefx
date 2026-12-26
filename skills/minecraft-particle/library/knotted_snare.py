"""발목 실매듭 · 대상 발목에 엉성하게 감긴 실이 한 번 팽팽하게 조여지고 매듭 끝부터 풀려나갑니다."""
# Spawn at the receiving entity’s feet. Supply its facing as variable.yaw.
from pixels import sprite, strip

TAGS = ['orbit', 'trail']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.19}
SECONDS = 4.38
COLORS = {'k': '212537', 'a': '424361', 'b': '657191', 'c': '92aed1', 'd': 'b8e3e4', 'e': 'e6fffa', 'f': 'ffffff'}
TILES = [
    (1, 3, """
.edcb
aa..a
"""),
    (1, 3, """
.eeec.
dcabba
"""),
    (1, 2, """
....e
..edb
baa..
"""),
    (1, 3, """
.b..a
"""),
    (3, 3, """
c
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
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,9);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.ca=Math.cos(v.a);"
    "v.sa=Math.sin(v.a);"
    "v.time=v.t-(.11+.057*v.j);"
    "v.d=1.13;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.l=1-v.u;"
    "v.angle=36*v.j+188*v.e;"
    "v.loose=Math.max(0,3.41*v.u-2.41);"
    "v.radius=.36+.28*v.l*v.l+.51*v.loose;"
    "v.x=v.radius*Math.sin(v.angle);"
    "v.y=.24+.07*v.sa+.15*v.loose;"
    "v.z=v.radius*Math.cos(v.angle);"
    "v.turn=23*v.sa+v.ca*121*v.loose;"
    "v.frame=(v.u<0.17?0:(v.u<0.69?1:(v.u<0.78?2:(v.u<0.9?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.01):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:knotted_snare",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/knotted_snare"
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
