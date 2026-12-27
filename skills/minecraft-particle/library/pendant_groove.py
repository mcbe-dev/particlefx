"""힙합 목걸이 · 금목걸이의 양쪽 사슬이 번갈아 출렁입니다. 묵직한 금장식이 반대쪽 어깨까지 크게 튄 뒤 두 번 흔들리며 가슴에 닿습니다."""
from pixels import sprite, strip

TAGS = ['glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.769}
SECONDS = 5.538
COLORS = {'a': '77391f', 'b': 'b5651c', 'c': 'e69b23', 'd': 'ffd85b', 'e': 'fff6be', 'f': 'fffff3', 'g': '5acdba', 'x': '1f6d77'}
TILES = [
    (3, 3, """
.d.
dbc
.b.
"""),
    (3, 3, """
.ed.
ecdc
.ba.
"""),
    (2, 3, """
.dcc.
e..bc
e..cc
.bba.
"""),
    (2, 2, """
.cedc.
eeggdc
edxgxc
cdxxbc
.baba.
"""),
    (1, 1, """
..dec...
.eeddcc.
edgggccc
edgfxgcc
cdxgxxcb
.ccbbba.
..bbaa..
"""),
    (2, 3, """
.edc..
ecccbc
.baaa.
"""),
    (3, 4, """
.d..
...b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.629-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,8);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.time=v.t-(0.47);"
    "v.d=1.951;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.p=v.j==0?1:1-.197*v.i-.176;"
    "v.r=.513*Math.sin(881*v.u)*Math.sin(143*v.u+37)*(1-.6*v.u);"
    "v.k=.89+.682*Math.abs(v.r);"
    "v.x=v.j==0?v.r:v.hand*.264*(1-v.p)+v.r*v.p;"
    "v.y=v.j==0?v.k:1.318*(1-v.p)+v.k*v.p;"
    "v.z=.224+.137*v.p;"
    "v.turn=v.j==0?71*v.r:v.hand*(25+67*v.r);"
    "v.frame=v.j==0?(v.u<.088?3:v.u<.784?4:v.u<.94?5:6):v.u<.108?0:v.u<.351?1:v.u<.854?2:6;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(v.j==0?.913:.572):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:pendant_groove",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/pendant_groove"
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
                "max_lifetime": "2.629-v.emitter_age"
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
