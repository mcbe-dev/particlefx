"""분쇄 장약 · 총구를 따라 짧고 굵은 불이 뿜어지고 끝에서 잔탄이 부채처럼 퍼집니다."""
from pixels import sprite, strip

TAGS = ['burst', 'trail']
PREVIEW = {'width': 5.52, 'height': 3.85, 'focus_z': 1.62, 'body': True, 'floor': 0, 'every': 1.13}
SECONDS = 2.26
COLORS = {'k': '34243c', 'a': '77304a', 'b': 'c14040', 'c': 'ff7337', 'd': 'ffb833', 'e': 'fff195', 'f': 'fffff7', 'g': '635858', 'x': '938478'}
TILES = [
    (2, 2, """
.ff.
eec.
ca.
"""),
    (1, 2, """
..ef..
efeddb
dcba..
"""),
    (1, 3, """
.dex.
.cba.
"""),
    (2, 3, """
.xg
bg.
"""),
    (3, 3, """
c
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.j=v.particle_random_1*20;"
    "v.t=v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.ca=Math.cos(v.a);"
    "v.sa=Math.sin(v.a);"
    "v.r=v.particle_random_2;"
    "v.time=v.t-(0);"
    "v.d=.39+.32*v.r;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.l=1-v.u;"
    "v.x=.32*v.l+1.31*v.sa*v.u;"
    "v.y=1.21+.43*v.ca*v.u;"
    "v.z=1.24+(1.51+.56*v.q)*v.u;"
    "v.turn=v.sa*115*v.u;"
    "v.frame=(v.u<0.09?0:(v.u<0.27?1:(v.u<0.44?2:(v.u<0.68?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.02-.38*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:crush_bolt",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/crush_bolt"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.973
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 19
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": 0.99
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
                    "texture_height": 40,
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
