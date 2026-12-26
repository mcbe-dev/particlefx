"""눈부심 · 눈가에 강한 빛이 한 번 번진 직후 눈이 가늘게 감기고 작은 잔상이 위로 날아갑니다."""
from pixels import sprite, strip

TAGS = ['burst', 'glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.59}
SECONDS = 3.18
COLORS = {'c': 'e69b23', 'd': 'ffd85b', 'e': 'fff6be', 'f': 'fffff3', 'g': '372438', 'x': '51424c'}
TILES = [
    (3, 3, """
e
d
"""),
    (2, 2, """
.f.
efe
.e.
"""),
    (1, 1, """
..e..
.efe.
efeed
.ece.
..d..
"""),
    (2, 3, """
gggg
..xx
"""),
    (2, 3, """
.ggg
xx..
"""),
    (2, 3, """
d..e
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
    "v.birth=1.45-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,3);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.time=v.t-(v.j<2?.116:.41+.061*v.j);"
    "v.d=v.j<2?.91:.62;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.hand*(.124+(v.j<2?0:.27*v.e));"
    "v.y=1.62+(v.j<2?.021*v.s:.39*v.u);"
    "v.z=0.259;"
    "v.turn=v.j<2?0:v.hand*148*v.u;"
    "v.frame=v.j<2?(v.u<.1?0:v.u<.21?1:v.u<.36?2:v.u<.71?3:4):(v.u<.61?5:6);"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.78):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:dazzled_blink",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/dazzled_blink"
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
                "max_lifetime": "1.45-v.emitter_age"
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
                    "texture_height": 56,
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
