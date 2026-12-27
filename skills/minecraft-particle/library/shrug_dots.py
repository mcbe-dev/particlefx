"""어깨 으쓱 · 양쪽 어깨가 올라가는 자리에 짧은 곡선이 나타나고 머리 위에는 대답 대신 점 세 개가 차례로 떠오릅니다."""
from pixels import sprite, strip

TAGS = ['icon', 'trail']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.86}
SECONDS = 3.72
COLORS = {'a': '45425e', 'b': '686686', 'c': '8c9bb3', 'd': 'b8c5ce', 'e': 'e5f3f0'}
TILES = [
    (1, 2, """
..ed.
.dcc.
cb...
"""),
    (1, 2, """
...ee
.edcc
db...
"""),
    (1, 3, """
e...c
..b..
"""),
    (2, 2, """
.ee.
eddb
.ba.
"""),
    (3, 3, """
dc
ba
"""),
    (3, 3, """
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
    "v.birth=1.72-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,4);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.time=v.t-(v.j<2?.11:.28+.163*(v.j-2));"
    "v.d=v.j<2?.73:1.08-.06*v.j;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.j<2?v.hand*(.44+.11*v.s):(v.j-3)*.19;"
    "v.y=v.j<2?1.28+.23*v.s:2.032+.087*v.e;"
    "v.z=0.086;"
    "v.turn=v.j<2?v.hand*9:0;"
    "v.frame=v.j<2?(v.u<.26?0:v.u<.62?1:v.u<.86?2:5):(v.u<.71?3:v.u<.88?4:5);"
    "v.flip=v.j<2?v.hand:1;"
    "v.size=(v.time>=0&&v.time<v.d)?(v.j<2?.95:.68):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:shrug_dots",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/shrug_dots"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.273
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 15
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.72-v.emitter_age"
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
