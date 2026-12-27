"""비전 이단 도약 · 발뒤꿈치 근처에 떠 있던 푸른 조각이 발바닥을 받쳤다가 양옆으로 쪼개지며 위로 감아오릅니다."""
# Spawn at the receiving entity’s feet. Supply its facing as variable.yaw.
from pixels import sprite, strip

TAGS = ['glow', 'burst']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.7}
SECONDS = 3.4
COLORS = {'k': '211736', 'a': '452b71', 'b': '6652a1', 'c': '9072d2', 'd': 'b3a2ff', 'e': 'deccff', 'f': 'fdf6ff', 'g': '337aca', 'x': '62e7ff'}
TILES = [
    (2, 3, """
.xd.
gcba
"""),
    (1, 2, """
..exx.
xxdcbb
dcba..
"""),
    (1, 2, """
.eed..
xxddba
g...aa
"""),
    (1, 3, """
...ex
gc..b
"""),
    (1, 3, """
.x..a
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
    "v.birth=1.56-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,9);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.sa=Math.sin(v.a);"
    "v.time=v.t-(.13+.117*v.i);"
    "v.d=0.79;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.l=1-v.u;"
    "v.pop=Math.max(0,(v.u-.43)/.57);"
    "v.x=v.hand*(.21+.36*v.l+.46*v.pop);"
    "v.y= .107+.23*v.l*v.l+(1+.53*v.q)*v.pop;"
    "v.z=.25+.14*v.sa+.31*v.pop;"
    "v.turn=v.hand*(12+102*v.pop);"
    "v.frame=(v.u<0.13?0:(v.u<0.26?1:(v.u<0.44?2:(v.u<0.58?3:(v.u<0.79?4:5)))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.12-.17*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:arcane_leap",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/arcane_leap"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.523
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 30
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.56-v.emitter_age"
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
                    "texture_height": 48,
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
