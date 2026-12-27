"""기름통 전소 · 검은 기름이 세 갈래로 쏟아집니다. 기름이 지나간 길을 따라 끝에서부터 불이 거꾸로 들어옵니다."""
from pixels import sprite, strip

TAGS = ['glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.72}
SECONDS = 5.44
COLORS = {'k': '35192a', 'a': '75202b', 'b': 'b03826', 'c': 'dc5423', 'd': 'f99c20', 'e': 'ffe064', 'f': 'fff6bb', 'g': '352637', 'x': '664151'}
TILES = [
    (2, 3, """
.xxgx.
xgggxg
gkgkgg
"""),
    (1, 3, """
.gggxxgx
xgxxxxgg
ggagagkg
"""),
    (1, 3, """
.gcgdxxg
gddecagc
xcgcdbab
"""),
    (1, 3, """
.eedddc.
deeffeeb
dcbdbaca
"""),
    (1, 4, """
.c..d.b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.6-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,11);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.time=v.t-(.115+.071*v.j);"
    "v.d=2.24-.056*v.j;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.seg=Math.floor(v.j/3);"
    "v.ang=Math.mod(v.j,3)*119+8*Math.sin(v.a);"
    "v.rad=.417*v.seg*v.e;"
    "v.x=Math.cos(v.ang)*v.rad;"
    "v.y=.022+.001*v.j;"
    "v.z=Math.sin(v.ang)*v.rad;"
    "v.turn=90-v.h+v.ang;"
    "v.frame=v.t<.41?0:(v.t<1.61-.16*v.seg?1:(v.t<1.88-.16*v.seg?2:(v.u<.86?3:4)));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.4):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:oily_spread",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/oily_spread"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.623
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 36
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.6-v.emitter_age"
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
                    "texture_height": 50,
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
            }
        }
    }
}
