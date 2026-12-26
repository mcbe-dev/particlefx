"""솜 틔우기 · 양손 사이에서 눌렸던 솜이 폭신하게 갈라지고 무게가 가벼운 잔털은 가운데서 천천히 떠오릅니다."""
from pixels import sprite, strip

TAGS = ['cloud', 'drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.12}
SECONDS = 4.24
COLORS = {'b': '686686', 'c': '8c9bb3', 'd': 'b8c5ce', 'e': 'e5f3f0', 'f': 'fffdf0'}
TILES = [
    (3, 3, """
deed
edcc
.bb.
"""),
    (2, 3, """
.eeed.
edfecd
ddccbb
.bccb.
"""),
    (1, 3, """
.de.ed.
efee.de
ecd.edb
.c.bb..
"""),
    (1, 3, """
..e...e
d..ee..
..b..c.
"""),
    (2, 4, """
e...d
"""),
    (4, 4, """
c
"""),
    (4, 4, """
e.
.d
"""),
    (4, 4, """
d
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=1.98-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,8);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(v.j<4?.11+.15*v.i:.26+.083*v.j);"
    "v.d=v.j<4?.91:.83;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.j<4?v.hand*(.079+.48*v.e):.17*Math.sin(v.a+344*v.u);"
    "v.y=v.j<4?1+.087*v.i+.144*v.s:.98+.61*v.u;"
    "v.z=.45+.18*v.q;"
    "v.turn=v.hand*(26*v.u+8*v.q);"
    "v.frame=v.j<4?Math.min(5,Math.floor(v.u*6)):v.u<.59?6:7;"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(.69+.27*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:cotton_card",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/cotton_card"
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
                "max_lifetime": "1.98-v.emitter_age"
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
                    "texture_height": 80,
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
