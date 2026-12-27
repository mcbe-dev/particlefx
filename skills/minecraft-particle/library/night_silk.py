"""은신 스며들기 · 발끝에서 검은 비단 같은 기운이 감아 올라가며 머리 위에서 한 가닥으로 가늘어집니다."""
# Spawn at the receiving entity’s feet. Supply its facing as variable.yaw.
from pixels import sprite, strip

TAGS = ['orbit', 'trail']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.1}
SECONDS = 4.2
COLORS = {'k': '211736', 'a': '452b71', 'b': '6652a1', 'c': '9072d2', 'd': 'b3a2ff', 'e': 'deccff', 'f': 'fdf6ff'}
TILES = [
    (1, 3, """
.cba.
bak..
"""),
    (1, 2, """
..dcb.
cbbaak
baakk.
"""),
    (1, 3, """
.bb..a
ba..kk
"""),
    (1, 3, """
.a..k
"""),
    (3, 3, """
k
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.96-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,13);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.time=v.t-(.12+.107*v.i);"
    "v.d=0.96;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.rad=.52+.17*v.s-.48*Math.clamp((v.t-1)/.59,0,1);"
    "v.angle=117*v.i+297*v.u;"
    "v.x=v.hand*v.rad*Math.sin(v.angle);"
    "v.y= .16+.18*v.i+.84*v.e;"
    "v.z=v.hand*v.rad*Math.cos(v.angle);"
    "v.turn=v.hand*(23-62*v.e);"
    "v.frame=(v.u<0.15?0:(v.u<0.41?1:(v.u<0.67?2:(v.u<0.84?3:4))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.11+.18*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:night_silk",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/night_silk"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.723
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 42
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.96-v.emitter_age"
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
