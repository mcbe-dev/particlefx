"""돌림노래 · 한 번 부른 선율을 서로 다른 길이의 세 음표가 다른 높이에서 따라 부르며 상체 주위를 느리게 한 번 감습니다."""
from pixels import sprite, strip

TAGS = ['orbit', 'glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.512}
SECONDS = 5.024
COLORS = {'b': '1e8466', 'c': '23ba7d', 'd': '68ed99', 'e': 'd7ffaf', 'g': '6895ee', 'x': 'd767a6', 'y': 'ffda6b'}
TILES = [
    (3, 4, """
ddc
cb.
"""),
    (2, 2, """
...ggg
..ggy.
..g...
..g...
dgg...
dc....
"""),
    (2, 2, """
...xxx
..xxy.
..xxx.
..x...
dxx...
dc....
"""),
    (1, 2, """
...yyyy.
...y..y.
...y..y.
..yy.dyy
dyy..dc.
dc......
"""),
    (2, 3, """
.d...g
e..x..
.y...d
"""),
    (3, 4, """
e..c
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.372-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,2);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(.071+.313*v.j);"
    "v.d=1.461;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.b=33+354*v.u;"
    "v.x=.794*Math.cos(v.b);"
    "v.y=1.161+.256*v.j+.517*v.u;"
    "v.z=.417*Math.sin(v.b);"
    "v.turn=19*Math.cos(2*v.b);"
    "v.frame=v.u<.11?0:v.u<.74?1+v.j:v.u<.91?4:5;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.023):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:harmony_spiral",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/harmony_spiral"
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
                "max_lifetime": "2.372-v.emitter_age"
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
