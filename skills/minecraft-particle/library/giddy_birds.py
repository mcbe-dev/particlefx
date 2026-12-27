"""어질어질 새떼 · 작은 노란 새 세 마리가 비틀거리며 머리의 앞과 뒤를 한 바퀴 날고 서로 다른 방향으로 달아납니다."""
from pixels import sprite, strip

TAGS = ['creature', 'orbit']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.2}
SECONDS = 4.4
COLORS = {'k': '241926', 'a': '77391f', 'b': 'b5651c', 'c': 'e69b23', 'd': 'ffd85b', 'e': 'fff6be', 'g': 'ff7437'}
TILES = [
    (3, 3, """
ed
cb
"""),
    (2, 2, """
..d.
.eka
gdcc
..b.
"""),
    (1, 2, """
..e..e
.ekae.
gddcc.
.cba..
"""),
    (1, 2, """
..e...
.ekadc
gddcc.
.aba..
"""),
    (1, 1, """
..e...
.ekac.
gddcc.
.abdc.
....c.
"""),
    (1, 3, """
e...c
.b...
"""),
    (2, 3, """
d.b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.06-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,2);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(0.157);"
    "v.d=1.72;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.b=120*v.j+422*v.u;"
    "v.r=.469+.54*Math.clamp((v.u-.76)*4,0,1);"
    "v.x=v.r*Math.cos(v.b);"
    "v.y=2.061+.093*Math.sin(3*v.b+117*v.j)+.237*Math.clamp((v.u-.72)*4,0,1);"
    "v.z=v.r*Math.sin(v.b);"
    "v.turn=13*Math.cos(3*v.b);"
    "v.frame=v.u<.08?0:v.u<.17?1:v.u<.83?2+Math.mod(Math.floor(v.time*13),3):v.u<.93?5:6;"
    "v.flip=Math.sin(v.b)>0?-1:1;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.767):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:giddy_birds",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/giddy_birds"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.173
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 9
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.06-v.emitter_age"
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
