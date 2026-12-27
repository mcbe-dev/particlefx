"""늪가스 점화 · 늪가스가 초록 기포로 올라옵니다. 작은 불꽃이 닿으면 옆 기포까지 파란 불길이 잇달아 번집니다."""
from pixels import sprite, strip

TAGS = ['glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.67}
SECONDS = 5.34
COLORS = {'k': '173240', 'a': '175866', 'b': '218e8d', 'c': '32b391', 'd': '6fdcaa', 'e': 'c1f9ce', 'f': 'f7ffe4', 'g': '2873cb', 'x': '72d8ff', 'y': 'ffe876'}
TILES = [
    (2, 2, """
.cd.
d.ab
.ba.
"""),
    (1, 2, """
.edc.
d...b
.aba.
"""),
    (2, 2, """
.xy.
.fgx
ggxb
"""),
    (1, 2, """
..f..
.xgx.
gffgg
xgggb
"""),
    (1, 3, """
.g..x
..f..
"""),
    (1, 3, """
g..b.
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.55-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,7);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.a=137.51*v.j;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.107+.089*v.j);"
    "v.d=1.81-.018*v.j;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.age=v.t-.86-.123*v.j;"
    "v.rise=Math.clamp((v.t-.1-.089*v.j)/.91,0,1);"
    "v.flash=Math.clamp(v.age/.52,0,1);"
    "v.x=-1.04+.29*v.j;"
    "v.y=.11+.49*v.rise+.34*v.flash;"
    "v.z=.31*Math.sin(v.a);"
    "v.turn=0;"
    "v.frame=v.age<0?(v.u<.19?0:1):(v.age<.11?2:(v.age<.29?3:(v.age<.43?4:5)));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(.94+.19*v.r):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:bog_ignition",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/bog_ignition"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.423
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 24
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.55-v.emitter_age"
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
