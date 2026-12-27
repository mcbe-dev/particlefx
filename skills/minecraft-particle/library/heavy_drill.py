"""나선 돌파 · 오른손의 창끝에서 솟은 두 줄의 불꽃이 서로를 감으며 앞으로 달리고 끝부터 검게 식습니다."""
from pixels import sprite, strip

TAGS = ['orbit', 'trail']
PREVIEW = {'width': 6.05, 'height': 3.85, 'focus_z': 1.87, 'body': True, 'floor': 0, 'every': 2.03}
SECONDS = 4.06
COLORS = {'k': '34243c', 'a': '77304a', 'b': 'c14040', 'c': 'ff7337', 'd': 'ffb833', 'e': 'fff195', 'f': 'fffff7', 'g': '473441', 'x': '886151'}
TILES = [
    (1, 3, """
.edc.
dba.
"""),
    (1, 3, """
.fedd
edcba
"""),
    (1, 3, """
..edx
xcggb
"""),
    (1, 3, """
.x.g.
g..a
"""),
    (3, 3, """
a
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.89-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,13);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.time=v.t-(.16+.107*v.i);"
    "v.d=0.82;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.l=1-v.u;"
    "v.rad=.14+.26*v.s;"
    "v.theta=686*v.u+15*v.i;"
    "v.x=.43*v.l+v.hand*v.rad*Math.cos(v.theta);"
    "v.y=1.18+v.hand*v.rad*Math.sin(v.theta);"
    "v.z=1.26+2.58*v.e;"
    "v.turn=v.theta;"
    "v.frame=(v.u<0.17?0:(v.u<0.52?1:(v.u<0.73?2:(v.u<0.89?3:4))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.11-.16*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:heavy_drill",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/heavy_drill"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.723
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 42
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.89-v.emitter_age"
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
