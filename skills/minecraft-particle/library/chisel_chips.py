"""끌 자국 · 끌을 댄 목재에서 얇은 대팻밥이 앞으로 말려 올라가다 가닥으로 풀립니다."""
from pixels import sprite, strip

TAGS = ['drift', 'trail']
PREVIEW = {'width': 3.25, 'height': 3.15, 'focus_z': 0.0, 'body': False, 'floor': 0.6, 'every': 1.69}
SECONDS = 3.38
COLORS = {'a': '67422c', 'b': '9e6c42', 'c': 'c8985a', 'd': 'edc886', 'e': 'fff2c0'}
TILES = [
    (2, 3, """
dbb
"""),
    (2, 3, """
eee.
..cb
"""),
    (2, 2, """
ddec
e..c
.bc.
"""),
    (1, 1, """
.eec.
e..db
e.cb.
.ac..
..ba.
"""),
    (1, 1, """
..de..
.d..c.
d..b..
cb....
..a...
"""),
    (2, 2, """
e...
d...
.c..
..bc
"""),
    (2, 3, """
d...
...b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.55-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,4);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.a=137.51*v.j;"
    "v.time=v.t-(.08+.132*v.j);"
    "v.d=0.73;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.hand*(.07+.28*v.u);"
    "v.y=.42*v.s-.32*v.u*v.u;"
    "v.z=.29*v.j+.69*v.e;"
    "v.turn=340*v.u+v.a;"
    "v.frame=Math.min(6,Math.floor(v.u*7));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:chisel_chips",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/chisel_chips"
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
                "max_lifetime": "1.55-v.emitter_age"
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
                    "texture_height": 56,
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
