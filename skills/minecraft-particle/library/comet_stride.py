"""혜성 발걸음 · 무릎 양옆을 때린 푸른빛이 발뒤꿈치를 훑고 긴 혜성 꼬리처럼 뒤로 늘어집니다."""
# Spawn at the receiving entity’s feet. Supply its facing as variable.yaw.
from pixels import sprite, strip

TAGS = ['glow', 'trail']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.93}
SECONDS = 3.86
COLORS = {'k': '152645', 'a': '283978', 'b': '3960b2', 'c': '448fea', 'd': '6adffd', 'e': 'c5fbff', 'f': 'ffffff'}
TILES = [
    (2, 4, """
.fee.
edcba
"""),
    (1, 4, """
..feeed
edccbaa
"""),
    (2, 4, """
.ed..c
d..ba
"""),
    (3, 4, """
e..c
"""),
    (4, 4, """
b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=1.79-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,11);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.time=v.t-(.13+.11*v.i);"
    "v.d=0.87;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.hand*(.36+.56*v.e);"
    "v.y= .71-.53*v.s+.37*v.u*v.u;"
    "v.z=.23-.97*v.e-.13*v.q;"
    "v.turn=v.hand*(47-89*v.u);"
    "v.frame=(v.u<0.13?0:(v.u<0.37?1:(v.u<0.57?2:(v.u<0.79?3:4))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.19-.16*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:comet_stride",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/comet_stride"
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
                "max_lifetime": "1.79-v.emitter_age"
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
