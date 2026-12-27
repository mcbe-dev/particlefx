"""골골송 · 목 양옆으로 번지는 낮은 진동이 느려지며 마지막에 따뜻한 음표 한 쌍이 떠오릅니다."""
from pixels import sprite, strip

TAGS = ['creature', 'drift']
PREVIEW = {'width': 3.25, 'height': 3.15, 'focus_z': 0.0, 'body': False, 'floor': 0.81, 'every': 2.2}
SECONDS = 4.4
COLORS = {'b': '9e6c42', 'c': 'c8985a', 'd': 'edc886', 'e': 'fff2c0', 'g': 'f89098', 'x': 'c44763'}
TILES = [
    (2, 3, """
ee.
.db
"""),
    (2, 2, """
.ee
..d
..c
.cc
"""),
    (2, 1, """
.ed.
...d
...c
..b.
.b..
"""),
    (2, 2, """
e...
..b.
b...
"""),
    (2, 3, """
d.b
"""),
    (2, 2, """
..gd
..x.
.gx.
gx..
"""),
    (2, 2, """
.gdd
..x.
.gx.
gx..
"""),
    (2, 3, """
g..
..x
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
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,7);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.time=v.t-(v.j<6?.11+.187*v.i:.95+.153*(v.j-6));"
    "v.d=v.j<6?.48:.74;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.hand*(.136+(v.j<6?.297*v.u:.237+.068*v.s));"
    "v.y=v.j<6?.042*Math.sin(720*v.u):.078+.43*v.e;"
    "v.z=0.061;"
    "v.turn=v.j<6?0:v.hand*21*v.s;"
    "v.frame=v.j<6?(v.u<.22?0:v.u<.52?1:v.u<.76?2:v.u<.91?3:4):v.u<.28?5:v.u<.82?6:7;"
    "v.flip=v.j<6?v.hand:1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:purr_waves",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/purr_waves"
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
                    "texture_height": 64,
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
