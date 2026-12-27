"""화염 수차 · 반쯤 타버린 물레가 수직으로 빠르게 회전하며 불붙은 살을 차례로 내던집니다."""
from pixels import sprite, strip

TAGS = ['glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.58}
SECONDS = 5.16
COLORS = {'k': '35192a', 'a': '75202b', 'b': 'b03826', 'c': 'dc5423', 'd': 'f99c20', 'e': 'ffe064', 'f': 'fff6bb', 'g': '673634', 'x': 'ab7746'}
TILES = [
    (1, 2, """
.xxgx.
ggaxg.
.bgcg.
"""),
    (1, 1, """
..d..
.deed
eeeed
dccgb
ccagb
"""),
    (1, 2, """
.efe..
efedcc
dddcbc
cbaabb
"""),
    (1, 3, """
.dc..e
b..ba.
"""),
    (1, 3, """
e..b.
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.46-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,11);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(.12+.08*v.j);"
    "v.d=1.82-.061*v.j;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.turn=30*v.j+253*v.t;"
    "v.rad=.669+.51*(Math.clamp((v.u-.67)/.33,0,1));"
    "v.x=Math.cos(v.turn)*v.rad;"
    "v.y=1.38+Math.sin(v.turn)*v.rad;"
    "v.z=-0.334;"
    "v.turn=v.turn-90;"
    "v.frame=v.t<.621?0:(v.u<.39?1:(v.u<.73?2:(v.u<.88?3:4)));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.43):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:burning_wheel",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/burning_wheel"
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
                "max_lifetime": "2.46-v.emitter_age"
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
