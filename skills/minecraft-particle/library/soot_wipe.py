"""검댕 닦기 · 광부의 얼굴 한쪽을 가로질러 잿빛 얼룩이 밀려나고 닦인 자리에서 맑은 물기가 반짝입니다."""
from pixels import sprite, strip

TAGS = ['glow', 'drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.63}
SECONDS = 3.26
COLORS = {'k': '241f36', 'a': '45425e', 'b': '686686', 'f': 'fffdf0', 'g': '70cdf0', 'x': 'b8fcfa'}
TILES = [
    (1, 1, """
bba.
akka
kaa.
"""),
    (1, 1, """
baa
aka
.kk
"""),
    (1, 1, """
gxg.
baba
.ak.
"""),
    (1, 1, """
.x.
xfx
.g.
"""),
    (1, 2, """
g.a
.k.
"""),
    (2, 2, """
a
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 6, 6)


UPDATE = (
    "v.birth=1.49-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,4);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.09+.123*v.j);"
    "v.d=0.72;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.r=Math.max(0,(v.u-.69)/.31);"
    "v.x=.088*(v.j-2)+.13*v.r;"
    "v.y=1.45+.049*Math.sin(60*v.j)-.37*v.r*v.r;"
    "v.z=.245+.036*v.q;"
    "v.turn=16*v.hand;"
    "v.frame=v.u<.21?0:v.u<.31?1:v.u<.42?2:v.u<.65?3:v.u<.82?4:5;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.63):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:soot_wipe",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/soot_wipe"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.273
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 15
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
                    "0.1875*v.size",
                    "0.1875*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 6,
                    "texture_height": 36,
                    "uv": [
                        "v.flip<0?6:0",
                        "6*v.frame"
                    ],
                    "uv_size": [
                        "6*v.flip",
                        6
                    ]
                }
            }
        }
    }
}
