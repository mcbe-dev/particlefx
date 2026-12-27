"""숨 참기 한계 · 입가에 맺힌 작은 기포가 한동안 떨리다 한꺼번에 터져 위로 새어 나갑니다."""
# Spawn at the receiving entity’s feet. Supply its facing as variable.yaw.
from pixels import sprite, strip

TAGS = ['drift', 'burst']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.82}
SECONDS = 3.64
COLORS = {'k': '182644', 'a': '285078', 'b': '287ea7', 'c': '27bed0', 'd': '72eef1', 'e': 'c5fbfc', 'f': 'f8ffff'}
TILES = [
    (2, 2, """
.ed.
dbc.
ca..
"""),
    (1, 2, """
.eed.
eb.cb
d..cb
.bba.
"""),
    (1, 2, """
..fee.
.ed.db
dc..ca
.baba.
"""),
    (1, 3, """
.d..c
..c..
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
    "v.birth=1.68-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,5);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.ca=Math.cos(v.a);"
    "v.sa=Math.sin(v.a);"
    "v.time=v.t-(.08+.073*v.j);"
    "v.d=.92+.047*v.j;"
    "v.leak=Math.clamp((v.t-.66)/(.34+.12*v.j),0,1);"
    "v.x= .04*v.sa+.29*v.ca*v.leak;"
    "v.y=1.52+.018*Math.sin(1306*v.t)+.54*v.leak;"
    "v.z=.34+.23*v.q*v.leak;"
    "v.turn=0;"
    "v.frame=v.t<.51?0:(v.t<.69?1:(v.leak<.58?2:(v.leak<.86?3:4)));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.63+.17*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:held_breath",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/held_breath"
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
                "max_lifetime": "1.68-v.emitter_age"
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
