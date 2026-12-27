"""스크래치 박자 · 발밑에 짧은 호가 세 겹으로 그어집니다. 손으로 판을 밀듯 앞으로 휙 돌다가 두 번 뒤로 끊어 당깁니다."""
from pixels import sprite, strip

TAGS = ['trail', 'glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.111}
SECONDS = 4.222
COLORS = {'a': '4d3069', 'b': '814ea2', 'c': 'b068d5', 'd': 'df99f0', 'e': 'ffcdee', 'f': 'fff9f8'}
TILES = [
    (4, 6, """
cccc.
dd..
"""),
    (2, 5, """
...dedd..
.ed....dc
dc......b
"""),
    (1, 5, """
...eeffed...
..dd.....ec.
.dc.......cc
dc.........b
"""),
    (2, 5, """
..d..de...
.c.....c..
db......ba
"""),
    (2, 6, """
c....d..b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 14, 14)


UPDATE = (
    "v.birth=1.971-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,5);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.time=v.t-(.114+.124*v.i);"
    "v.d=1.395;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.b=118*Math.min(1,2.21*v.u)-36*Math.clamp((v.u-.472)*9,0,1)-52*Math.clamp((v.u-.699)*8,0,1);"
    "v.x=v.hand*(.561+.19*v.i)*Math.cos(v.b);"
    "v.y=.023+.003*v.i;"
    "v.z=v.hand*(.561+.19*v.i)*Math.sin(v.b);"
    "v.turn=v.b-90+180*Math.mod(v.j,2)-(v.yaw??0);"
    "v.frame=(v.u<0.13?0:(v.u<0.31?1:(v.u<0.76?2:(v.u<0.9?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.046+.16*v.i):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:vinyl_scratch",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/vinyl_scratch"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.323
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 18
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.971-v.emitter_age"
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
                    "0.4375*v.size",
                    "0.4375*v.size"
                ],
                "facing_camera_mode": "direction_z",
                "uv": {
                    "texture_width": 14,
                    "texture_height": 70,
                    "uv": [
                        "v.flip<0?14:0",
                        "14*v.frame"
                    ],
                    "uv_size": [
                        "14*v.flip",
                        14
                    ]
                },
                "direction": {
                    "mode": "custom",
                    "custom_direction": [
                        0,
                        -1,
                        0
                    ]
                }
            }
        }
    }
}
