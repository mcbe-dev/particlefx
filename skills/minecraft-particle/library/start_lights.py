"""출발 신호 · 출발선 중앙에서 세 신호등이 하나씩 붉게 켜지고 모두 초록색으로 바뀝니다."""
from pixels import sprite, strip

TAGS = ['icon', 'glow']
PREVIEW = {'width': 3.25, 'height': 3.15, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.2}
SECONDS = 4.4
COLORS = {'k': '241f36', 'a': '45425e', 'b': '686686', 'g': 'c63032', 'x': 'ff7d52', 'y': '12b671', 'z': '75ff8a'}
TILES = [
    (2, 2, """
aaaa
abka
akka
aaaa
"""),
    (1, 1, """
.aaa.
axgga
aggga
aggga
.aaa.
"""),
    (1, 1, """
.aaa.
azyya
ayyya
ayyya
.aaa.
"""),
    (2, 2, """
.z..
.y..
..y.
"""),
    (3, 3, """
y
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
    "v.time=v.t-(0.21);"
    "v.d=1.69;"
    "v.x=.38*(v.j-1);"
    "v.y=1.94;"
    "v.z=0;"
    "v.turn=0;"
    "v.frame=v.t<.35+.27*v.j?0:v.t<1.19?1:v.t<1.64?2:v.t<1.83?3:4;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:start_lights",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/start_lights"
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
