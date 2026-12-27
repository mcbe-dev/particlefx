"""붉은 샘 · 지면 가장자리의 붉은 기운이 잇달아 중앙으로 몰려 위로 감아 오릅니다."""
# Spawn at the exact surface impact coordinates.
from pixels import sprite, strip

TAGS = ['orbit', 'glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.03}
SECONDS = 4.06
COLORS = {'k': '351b36', 'a': '7c193a', 'b': 'c52a4a', 'c': 'fa4857', 'd': 'ff936c', 'e': 'ffd79b', 'f': 'fffbed'}
TILES = [
    (1, 3, """
.dcba
"""),
    (1, 3, """
.eedc.
dccbaa
"""),
    (1, 3, """
.efed.
dcbaa.
"""),
    (2, 3, """
.ed.
.ca.
"""),
    (2, 3, """
b..a
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.j=v.particle_random_1*20;"
    "v.t=v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.r=v.particle_random_2;"
    "v.time=v.t-(.31*v.r);"
    "v.d=1.09+.26*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.theta=v.a+249*v.u;"
    "v.rise=Math.max(0,(v.u-.39)/.61);"
    "v.rad=1.33-1.19*v.e;"
    "v.x=Math.cos(v.theta)*v.rad;"
    "v.y= .136+.19*v.s+1.58*v.rise;"
    "v.z=Math.sin(v.theta)*v.rad;"
    "v.turn=v.theta;"
    "v.frame=(v.u<0.13?0:(v.u<0.39?1:(v.u<0.62?2:(v.u<0.78?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.03):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:crimson_fount",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/crimson_fount"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.923
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 18
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": 1.89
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
