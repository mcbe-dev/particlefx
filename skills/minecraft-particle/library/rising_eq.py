"""박자 타는 불빛 · 발뒤꿈치 양쪽에서 짧은 청록색 막대들이 박자에 맞춰 높낮이를 바꾸며 위쪽부터 노랗게 달아오릅니다."""
from pixels import sprite, strip

TAGS = ['glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.178}
SECONDS = 4.356
COLORS = {'b': '1e8466', 'c': '23ba7d', 'd': '68ed99', 'e': 'd7ffaf', 'g': 'ffc747', 'x': 'fd6e67'}
TILES = [
    (3, 6, """
bb
"""),
    (3, 5, """
dd
bb
"""),
    (3, 4, """
dd
cc
bb
"""),
    (3, 3, """
gg
dd
cc
bb
"""),
    (3, 2, """
xx
gg
dd
cc
bb
"""),
    (3, 5, """
e.
.c
"""),
    (3, 6, """
b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.038-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,7);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.time=v.t-(0.41);"
    "v.d=1.422;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=v.hand*(.359+.179*v.i);"
    "v.y=0.237;"
    "v.z=-0.134;"
    "v.turn=0;"
    "v.frame=v.u<.78?Math.floor(2.46+2.39*Math.sin(1137*v.u+77*v.i)):v.u<.93?5:6;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.17):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:rising_eq",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/rising_eq"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.423
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 24
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.038-v.emitter_age"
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
