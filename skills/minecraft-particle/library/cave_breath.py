"""동굴 숨결 · 전방 일직선상의 분출구에서 뿌연 공기가 기둥으로 솟아오르고 위에서 뭉게뭉게 풀립니다."""
from pixels import sprite, strip

TAGS = ['cloud', 'trail']
PREVIEW = {'width': 5.74, 'height': 3.85, 'focus_z': 1.72, 'body': True, 'floor': 0, 'every': 2.07}
SECONDS = 4.14
COLORS = {'k': '293438', 'a': '486069', 'b': '657e87', 'c': '809f9a', 'd': 'a2bbb2', 'e': 'cbdaca', 'f': 'f6efd8'}
TILES = [
    (3, 4, """
.ec.
dca.
"""),
    (2, 3, """
.edc.
ddcba
.cbb.
.bb..
"""),
    (1, 2, """
.eedcc.
efedcca
dedccba
.ccbba.
.bbaa..
"""),
    (1, 3, """
..eed..
.dc..da
da...bb
.b..a..
"""),
    (2, 4, """
.c..b
a...a
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=1.93-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,11);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.ca=Math.cos(v.a);"
    "v.sa=Math.sin(v.a);"
    "v.time=v.t-(.1+.146*Math.floor(v.j/2)+.051*Math.mod(v.j,2));"
    "v.d=0.84;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.x=.13*v.hand+.33*v.sa*v.u;"
    "v.y=.13+(1.12+.61*v.q)*v.e;"
    "v.z=.94+.47*v.i+.16*v.ca*v.u;"
    "v.turn=v.sa*54*v.u;"
    "v.frame=(v.u<0.14?0:(v.u<0.34?1:(v.u<0.59?2:(v.u<0.83?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.99+.38*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:cave_breath",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/cave_breath"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.623
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 36
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.93-v.emitter_age"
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
                    "texture_height": 50,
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
