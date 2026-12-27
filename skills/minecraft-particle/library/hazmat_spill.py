"""위험물질 누출 · 검은 기름 위로 노란빛이 올라옵니다. 세 방향의 독성 경고 무늬가 맞물리고 바깥부터 기름에 잠깁니다."""
from pixels import sprite, strip

TAGS = ['glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.63}
SECONDS = 5.26
COLORS = {'k': '1d1b2b', 'a': '363247', 'b': '494457', 'c': '776c7f', 'd': '9992a1', 'e': 'ccc5cf', 'f': 'f3f3f6', 'g': 'b5920d', 'x': 'ffd932', 'y': 'fffa89'}
TILES = [
    (2, 3, """
.bbbaab.
bbaaaaab
abakkkab
aaakkkaa
baakkkaa
..abbaa.
"""),
    (2, 3, """
.bbbbba.
gggxaagb
gxyyxxga
axyyxxga
agxyxab.
..agxa..
"""),
    (1, 3, """
.gxxxxxg.
xyyyyyyyx
gxyyyyyxg
.gxyyyxg.
..gxyxg..
...ggg...
"""),
    (2, 4, """
.g....g.
bxx..aaa
aa..aka
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 12, 12)


UPDATE = (
    "v.birth=2.51-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,3);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(.121+.109*v.j);"
    "v.d=1.99-.089*v.j;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.ang=120*v.j+90;"
    "v.rad=v.j==3?0:.837-.244*v.e;"
    "v.x=Math.cos(v.ang)*v.rad;"
    "v.y=.022+.001*v.j;"
    "v.z=Math.sin(v.ang)*v.rad;"
    "v.turn=90-v.h+v.ang-90;"
    "v.frame=v.j==3?(v.u<.8?2:3):(v.u<.29?0:(v.u<.51?1:(v.u<.81?2:3)));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(v.j==3?.41:1.59):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:hazmat_spill",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/hazmat_spill"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.223
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 12
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.51-v.emitter_age"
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
                    "0.375*v.size",
                    "0.375*v.size"
                ],
                "facing_camera_mode": "direction_z",
                "uv": {
                    "texture_width": 12,
                    "texture_height": 48,
                    "uv": [
                        "v.flip<0?12:0",
                        "12*v.frame"
                    ],
                    "uv_size": [
                        "12*v.flip",
                        12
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
