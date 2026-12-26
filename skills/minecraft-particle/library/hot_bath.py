"""온탕 입수 · 물에 들어간 캐릭터의 허리 양옆에서 따뜻한 김이 피어나 어깨 뒤로 부드럽게 휘어집니다."""
from pixels import sprite, strip

TAGS = ['cloud', 'drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.54}
SECONDS = 5.08
COLORS = {'b': '686686', 'c': '8c9bb3', 'd': 'b8c5ce', 'e': 'e5f3f0', 'f': 'fffdf0', 'g': 'ddc0ae', 'x': 'ffe4ce'}
TILES = [
    (3, 4, """
xxg
ggc
"""),
    (2, 3, """
.xeg.
exggg
.gbc.
"""),
    (1, 3, """
..feee.
eedexed
ee..dcc
.ddbbc.
"""),
    (2, 3, """
.efed.
ed..db
d....c
.c..b.
"""),
    (2, 3, """
eed..d
d....b
..b...
"""),
    (3, 4, """
e..d
..c.
"""),
    (4, 4, """
c
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.4-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,7);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.12+.267*v.i);"
    "v.d=1.09+.14*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.hand*(.39+.24*v.s+.09*Math.sin(v.a+400*v.u));"
    "v.y=.71+.95*v.u+.19*v.q;"
    "v.z=.18-.64*v.e+.19*Math.sin(v.a);"
    "v.turn=v.hand*(8+35*v.u);"
    "v.frame=Math.min(6,Math.floor(v.u*7));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(.76+.26*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:hot_bath",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/hot_bath"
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
                "max_lifetime": "2.4-v.emitter_age"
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
                    "texture_height": 70,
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
