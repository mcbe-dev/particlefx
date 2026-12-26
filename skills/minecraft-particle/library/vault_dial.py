"""번호 맞추기 · 금고 다이얼 가장자리에서 여섯 톱니가 차례로 움직이고 정답에 맞춘 톱니부터 청록색으로 잠깁니다."""
from pixels import sprite, strip

TAGS = ['orbit', 'glow']
PREVIEW = {'width': 3.25, 'height': 3.15, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.25}
SECONDS = 4.5
COLORS = {'a': '77391f', 'b': 'b5651c', 'c': 'e69b23', 'd': 'ffd85b', 'e': 'fff6be', 'g': '308b82', 'x': '66e7c0', 'y': 'd5ffd6'}
TILES = [
    (2, 2, """
db
ba
"""),
    (1, 1, """
.ed.
dccb
.ba.
"""),
    (1, 1, """
eddc
dcba
.ba.
"""),
    (1, 1, """
yxxg
xggg
.ga.
"""),
    (1, 1, """
.y.
xyx
.g.
"""),
    (1, 2, """
x..g
"""),
    (2, 2, """
g
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 6, 6)


UPDATE = (
    "v.birth=2.11-v.particle_lifetime;"
    "v.id=Math.clamp(Math.floor(v.birth*30-0.001),0,11);"
    "v.j=Math.floor(v.id/2);"
    "v.side=1-2*Math.mod(v.id,2);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(.09+.112*v.j);"
    "v.d=1.76-.088*v.j;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.b=60*v.j+30-30*Math.min(1,v.u/.49);"
    "v.r=.31-.069*Math.min(1,v.u/.56);"
    "v.x=v.r*Math.sin(v.b);"
    "v.y=.95+v.r*Math.cos(v.b);"
    "v.z=0;"
    "v.turn=v.b*v.side;"
    "v.frame=v.u<.09?0:v.u<.29?1:v.u<.48?2:v.u<.58?4:v.u<.84?3:v.u<.94?5:6;"
    "v.flip=v.side;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
    "v.axis=v.h-90+0;"
    "v.pitch=0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:vault_dial",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/vault_dial"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.41
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 24
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.11-v.emitter_age"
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
                    "0.1875*v.size",
                    "0.1875*v.size"
                ],
                "facing_camera_mode": "direction_z",
                "uv": {
                    "texture_width": 6,
                    "texture_height": 42,
                    "uv": [
                        "v.flip<0?6:0",
                        "6*v.frame"
                    ],
                    "uv_size": [
                        "6*v.flip",
                        6
                    ]
                },
                "direction": {
                    "mode": "custom",
                    "custom_direction": [
                        "-v.side*Math.sin(v.axis)*Math.cos(v.pitch)",
                        "v.side*Math.sin(v.pitch)",
                        "v.side*Math.cos(v.axis)*Math.cos(v.pitch)"
                    ]
                }
            }
        }
    }
}
