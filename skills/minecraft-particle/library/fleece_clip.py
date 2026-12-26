"""양털 깎기 · 가위가 닿은 곳에서 말린 양털 여러 뭉치가 튀어나와 아래로 풀리며 떨어집니다."""
from pixels import sprite, strip

TAGS = ['drift', 'burst']
PREVIEW = {'width': 3.25, 'height': 3.15, 'focus_z': 0.0, 'body': False, 'floor': 0.78, 'every': 1.35}
SECONDS = 2.7
COLORS = {'a': '67422c', 'b': '9e6c42', 'c': 'c8985a', 'd': 'edc886', 'e': 'fff2c0', 'f': 'fffff8'}
TILES = [
    (3, 4, """
.ed.
dca
"""),
    (1, 2, """
..eed.
.efdea.
dfeadb.
.ddcb.
..aa..
"""),
    (2, 2, """
.dee..
efced.
dd.adb
.cdeb.
..ba..
"""),
    (2, 3, """
..e.e.
ec..de
d..bb.
.acb..
"""),
    (2, 3, """
.e....
...d..
.b...d
"""),
    (3, 4, """
..d.
.c..
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.j=v.particle_random_1*20;"
    "v.t=v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.16*v.q);"
    "v.d=.6+.22*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=(.18+.64*v.e)*Math.cos(v.a);"
    "v.y=.38*v.s-.57*v.u*v.u;"
    "v.z=(.16+.51*v.e)*Math.sin(v.a);"
    "v.turn=v.a+180*v.u;"
    "v.frame=Math.min(5,Math.floor(v.u*6));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:fleece_clip",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/fleece_clip"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.423
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 8
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": 1.21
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
                    "texture_height": 60,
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
