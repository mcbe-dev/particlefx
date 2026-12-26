"""풀꽃 자취 · 한 걸음 자리에 작은 꽃이 차례로 피었다가 꽃잎과 줄기 순으로 사라집니다."""
from pixels import sprite, strip

TAGS = ['drift', 'magic']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 1.69}
SECONDS = 3.38
COLORS = {'k': '1e4624', 'a': '427532', 'b': '80bc45', 'c': 'b3da56', 'd': 'd94867', 'e': 'ff8c99', 'f': 'fff2ad', 'g': 'fffef4'}
TILES = [
    (2, 7, """
..c...
.ba...
"""),
    (2, 5, """
..b...
.ca..c
..aba.
...a..
"""),
    (2, 3, """
..d...
..ca..
...a..
bc.b.c
.ababa
...a..
"""),
    (2, 1, """
..ee..
.effd.
.dged.
..db..
...b..
bc.b.c
.ababa
...a..
"""),
    (2, 1, """
..ff..
.fggf.
.fgff.
..fb..
...b..
bc.b.c
.ababa
...a..
"""),
    (2, 1, """
e...e.
......
.d....
...b..
...b..
bc.b.c
.ababa
...a..
"""),
    (2, 6, """
...b..
.c...c
..aba.
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=1.55-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,4);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.11+.082*v.j);"
    "v.d=1.13-.07*v.j;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=(.19+.27*v.q)*Math.cos(v.a);"
    "v.y=0.212;"
    "v.z=(.19+.27*v.q)*Math.sin(v.a);"
    "v.turn=0;"
    "v.frame=v.u<.09?0:(v.u<.18?1:(v.u<.27?2:(v.u<.72?(v.hand>0?3:4):(v.u<.84?5:6))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.85):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:bloom_step",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/bloom_step"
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
