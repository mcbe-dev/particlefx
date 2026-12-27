"""긴장 풀림 · 어깨 양쪽에 팽팽하게 솟았던 선이 힘없이 아래로 꺾이고 길게 내쉰 숨이 한쪽으로 가라앉습니다."""
from pixels import sprite, strip

TAGS = ['cloud', 'trail']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.84}
SECONDS = 3.68
COLORS = {'a': '45425e', 'b': '686686', 'c': '8c9bb3', 'd': 'b8c5ce', 'e': 'e5f3f0'}
TILES = [
    (3, 2, """
e
d
b
"""),
    (2, 2, """
..e.
.dd.
.b..
"""),
    (2, 2, """
.ddd
d...
b...
"""),
    (3, 3, """
dc
b.
"""),
    (3, 3, """
c
"""),
    (2, 2, """
.ed.
decb
.bba
"""),
    (1, 2, """
eedc.
d..bb
.ba..
"""),
    (2, 3, """
e..d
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
    "v.birth=1.7-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,4);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(v.j<2?.1:.31+.096*v.j);"
    "v.d=v.j<2?.87:.76;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.x=v.j<2?v.hand*(.49+.12*v.e):.53*v.e;"
    "v.y=v.j<2?1.47-.59*v.u*v.u:1.48-.42*v.u;"
    "v.z=v.j<2?.051:.34+.27*v.e+.083*v.q;"
    "v.turn=v.j<2?v.hand*97*v.u:0;"
    "v.frame=v.j<2?Math.min(4,Math.floor(5*v.u)):v.u<.23?5:v.u<.46?6:v.u<.73?7:8;"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.86):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:relief_drop",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/relief_drop"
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
                "max_lifetime": "1.7-v.emitter_age"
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
                    "texture_height": 72,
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
