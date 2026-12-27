"""폭심지 탄흔 · 폭심지에서 불그스름한 재가 톱니처럼 퍼져나가고 검은 탄 자국만 차례로 식어갑니다."""
from pixels import sprite, strip

TAGS = ['burst']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.33}
SECONDS = 4.66
COLORS = {'k': '1d1b2b', 'a': '363247', 'b': '494457', 'c': '776c7f', 'd': '9992a1', 'e': 'ccc5cf', 'f': 'f3f3f6', 'g': 'a03b2a', 'x': 'ee8151'}
TILES = [
    (1, 3, """
.xggxg.
gabbgaa
bbkaaaa
"""),
    (1, 3, """
...g..x.
.gxbabc.
cbbbaka.
baaakaka
"""),
    (1, 3, """
.b..c.a.
b.akaak.
baaaakak
"""),
    (1, 4, """
.a...a.a
b..a.ak.
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.21-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,8);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.137+.061*v.j);"
    "v.d=1.43+.117*v.r;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.ang=40*v.j;"
    "v.rad=(.421+.247*v.q)*v.e;"
    "v.x=Math.cos(v.ang)*v.rad;"
    "v.y=.022+.001*v.j;"
    "v.z=Math.sin(v.ang)*v.rad;"
    "v.turn=90-v.h+v.ang-89;"
    "v.frame=(v.u<0.21?0:(v.u<0.43?1:(v.u<0.81?2:3)));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.43):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:blast_soot",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/blast_soot"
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
                "max_lifetime": "2.21-v.emitter_age"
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
                "facing_camera_mode": "direction_z",
                "uv": {
                    "texture_width": 10,
                    "texture_height": 40,
                    "uv": [
                        "v.flip<0?10:0",
                        "10*v.frame"
                    ],
                    "uv_size": [
                        "10*v.flip",
                        10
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
            },
            "minecraft:particle_appearance_lighting": {}
        }
    }
}
