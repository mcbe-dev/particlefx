"""붉은 맹세 · 두 손목을 각각 감은 붉은 실이 한 줄로 이어지고 가운데서 뛰는 불빛이 몸 안으로 스며듭니다."""
# Spawn at the receiving entity’s feet. Supply its facing as variable.yaw.
from pixels import sprite, strip

TAGS = ['trail', 'glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.21}
SECONDS = 4.42
COLORS = {'k': '351b36', 'a': '7c193a', 'b': 'c52a4a', 'c': 'fa4857', 'd': 'ff936c', 'e': 'ffd79b', 'f': 'fffbed'}
TILES = [
    (1, 3, """
...ddc.
.dc..ab
ba...a.
"""),
    (1, 4, """
.cbcba..
ba..bacb
"""),
    (2, 3, """
..ee..
.eddc.
dcbba.
.baa..
"""),
    (2, 4, """
..d..c
b..a..
"""),
    (3, 4, """
c..a
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.07-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,11);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.time=v.t-(.13+.113*v.i);"
    "v.d=1.04;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.l=1-v.u;"
    "v.join=Math.clamp(2.37*v.u-.61,0,1);"
    "v.x=v.hand*(.45+.17*Math.sin(433*v.u)*(1-v.join)-.41*v.join);"
    "v.y= .73+.071*Math.cos(433*v.u)+.43*v.join;"
    "v.z=.29+.13*v.s;"
    "v.turn=v.hand*(71*v.l+41*v.s);"
    "v.frame=(v.u<0.16?0:(v.u<0.34?1:(v.u<0.57?2:(v.u<0.81?3:4))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.03+.19*v.join*Math.abs(Math.sin(691*v.t))):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:red_vow",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/red_vow"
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
                "max_lifetime": "2.07-v.emitter_age"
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
