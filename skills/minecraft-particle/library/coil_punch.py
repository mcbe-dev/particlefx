"""주먹에 감긴 전류 · 오른손을 돌려 감은 전류가 손을 뻗는 순간 각진 번개 가닥으로 풀리며 짧게 튑니다."""
from pixels import sprite, strip

TAGS = ['orbit', 'glow']
PREVIEW = {'width': 4.16, 'height': 3.85, 'focus_z': 0.96, 'body': True, 'floor': 0, 'every': 1.69}
SECONDS = 3.38
COLORS = {'k': '152645', 'a': '283978', 'b': '3960b2', 'c': '448fea', 'd': '6adffd', 'e': 'c5fbff', 'f': 'ffffff'}
TILES = [
    (2, 3, """
.ce.
eb.
"""),
    (1, 2, """
.ef..
.edc
cc..
"""),
    (1, 2, """
..f..
.ef..
dddde
...db
"""),
    (1, 2, """
...fe
..ed.
dded.
b....
"""),
    (1, 3, """
.d..c
"""),
    (3, 3, """
b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.55-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,7);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.ca=Math.cos(v.a);"
    "v.sa=Math.sin(v.a);"
    "v.time=v.t-(.09+.068*v.j);"
    "v.d=0.77;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.fire=Math.clamp((v.t-.66)/.26,0,1);"
    "v.wrap=1-v.fire;"
    "v.angle=45*v.j+483*v.t;"
    "v.x=.36+.31*v.wrap*Math.cos(v.angle)-.28*v.fire+.27*v.sa*v.fire;"
    "v.y=1.26+.24*v.wrap*Math.sin(v.angle)+.23*v.ca*v.fire;"
    "v.z=1.31+.14*v.sa*v.wrap+.63*v.fire;"
    "v.turn=v.angle;"
    "v.frame=(v.u<0.17?0:(v.u<0.35?1:(v.u<0.48?2:(v.u<0.68?3:(v.u<0.87?4:5)))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.82+.22*v.q):0;"
    "v.x=v.x*.56;"
    "v.y=1.68+(v.y-1.68)*.56;"
    "v.z=v.z*.56;"
    "v.size=v.size*.56;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:coil_punch",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/coil_punch"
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
                    "0.25*v.size",
                    "0.25*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 8,
                    "texture_height": 48,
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
