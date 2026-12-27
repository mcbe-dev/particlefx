"""축배의 거품 · 손을 든 자리에 쌓인 금빛 거품이 넘쳐 흐르고 투명한 방울들이 위로 솟습니다."""
from pixels import sprite, strip

TAGS = ['cloud', 'glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.25}
SECONDS = 4.5
COLORS = {'b': 'b5651c', 'c': 'e69b23', 'd': 'ffd85b', 'e': 'fff6be', 'f': 'fffff3'}
TILES = [
    (3, 3, """
ec
cb
"""),
    (1, 2, """
.eed.
efdec
.dcbb
"""),
    (1, 2, """
eedd.
deedc
.cdb.
"""),
    (1, 3, """
d.c.b
.b.c.
"""),
    (2, 2, """
.ef.
ecbd
.dc.
"""),
    (2, 2, """
.de.
e..d
.cc.
"""),
    (2, 3, """
d..e
.b..
"""),
    (3, 3, """
d
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.11-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,10);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.069+.083*v.j);"
    "v.d=.815+.21*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=.47+(v.j<4?.149*v.hand*v.e:(.219*v.e+.098)*Math.cos(v.a));"
    "v.y=1.329+(v.j<4?.126*v.s-.331*v.u*v.u:.756*v.u+.108*v.q);"
    "v.z=.367+.117*Math.sin(v.a);"
    "v.turn=0;"
    "v.frame=v.j<4?(v.u<.13?0:v.u<.41?1:v.u<.72?2:3):v.u<.41?4:v.u<.74?5:v.u<.92?6:7;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.64+.32*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:sparkling_toast",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/sparkling_toast"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.573
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 33
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.11-v.emitter_age"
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
