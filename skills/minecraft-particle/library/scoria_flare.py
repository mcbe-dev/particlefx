"""용재 들끓기 · 전방 바닥에서 용암 방울이 거품처럼 부풀어 터진 뒤 검게 식은 껍질이 다시 떨어집니다."""
from pixels import sprite, strip

TAGS = ['burst', 'cloud']
PREVIEW = {'width': 5.41, 'height': 3.85, 'focus_z': 1.56, 'body': True, 'floor': 0, 'every': 2.13}
SECONDS = 4.26
COLORS = {'k': '34243c', 'a': '77304a', 'b': 'c14040', 'c': 'ff7337', 'd': 'ffb833', 'e': 'fff195', 'f': 'fffff7'}
TILES = [
    (3, 3, """
.de.
edcb
abba
"""),
    (2, 2, """
..ee..
.efdeb
edcccb
dccaba
baaka.
"""),
    (1, 2, """
..edf..
.ee..d.
ed...db
ca....a
.b..ka.
"""),
    (2, 3, """
d..c.
....b
ab..a
.k..k
"""),
    (3, 3, """
.b..
.ka.
a.kk
"""),
    (4, 4, """
.k
a.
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
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.ca=Math.cos(v.a);"
    "v.sa=Math.sin(v.a);"
    "v.r=v.particle_random_2;"
    "v.time=v.t-(.93*v.r);"
    "v.d=.72+.19*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.x=1.01*v.sa;"
    "v.y=.12+(.47+.52*v.q)*v.s*v.s;"
    "v.z=2.19+.95*v.ca;"
    "v.turn=v.sa*Math.max(0,347*v.u-109);"
    "v.frame=(v.u<0.09?0:(v.u<0.27?1:(v.u<0.47?2:(v.u<0.71?3:(v.u<0.86?4:5)))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.8+.44*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:scoria_flare",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/scoria_flare"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 1.073
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 21
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": 1.99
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
