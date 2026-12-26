"""북실 꿰기 · 베틀 중앙에서 호출하면 나무 북이 왕복하고 그 뒤로 날실 사이에 금실이 걸립니다."""
from pixels import sprite, strip

TAGS = ['structure', 'trail']
PREVIEW = {'width': 3.25, 'height': 3.15, 'focus_z': 0.0, 'body': False, 'floor': 0.64, 'every': 2}
SECONDS = 4
COLORS = {'a': '67422c', 'b': '9e6c42', 'c': 'c8985a', 'd': 'edc886', 'e': 'fff2c0', 'f': 'fffff8', 'g': '4f5a93', 'x': '8496c6'}
TILES = [
    (1, 3, """
..cedc.
dedfedb
.cbcca.
"""),
    (3, 2, """
x.g
x.g
edd
x.g
g.g
"""),
    (3, 2, """
x.g
x.g
gee
x.g
g.g
"""),
    (3, 2, """
x.g
x.g
g.c
x.g
g.g
"""),
    (3, 3, """
.g.
.g.
.c.
"""),
    (4, 4, """
d
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=1.86-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,8);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(v.j==0?.07:.08+.079*v.j);"
    "v.d=v.j==0?1.28:1.52-.075*v.j;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=v.j==0?1.45*(1-Math.abs(1-2*v.u))-.72:v.j*.17-.72;"
    "v.y=v.j==0?.18-.11*v.u:.14;"
    "v.z=v.j==0?.11:0;"
    "v.turn=0;"
    "v.frame=v.j==0?(v.u<.91?0:5):v.u<.4?1:v.u<.67?2:v.u<.84?3:v.u<.92?4:5;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:loom_throw",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/loom_throw"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.473
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 27
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.86-v.emitter_age"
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
                    "texture_height": 60,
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
