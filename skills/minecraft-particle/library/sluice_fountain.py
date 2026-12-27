"""소화전 파열 · 구멍 위로 솟구친 굵은 물기둥이 꼭대기에서 좌우로 휩니다. 흩어진 물이 양쪽 바닥을 세차게 때립니다."""
from pixels import sprite, strip

TAGS = ['cloud']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.57}
SECONDS = 5.14
COLORS = {'k': '172f58', 'a': '216298', 'b': '308ec2', 'c': '51c1df', 'd': '8ae4f0', 'e': 'bff8fa', 'f': 'f3ffff'}
TILES = [
    (1, 3, """
.fefedc
eeccdbb
cdecbba
"""),
    (1, 3, """
.fefeed.
fedecddd
dbbccbba
"""),
    (1, 3, """
..fe.ed
edcb.db
cab..ba.
"""),
    (1, 4, """
.fe..dec
ddccbbb.
"""),
    (2, 4, """
d...ec
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.45-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,15);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.114+.121*v.i);"
    "v.d=1.31+.093*v.r;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.arc=4*v.u*(1-v.u);"
    "v.x=v.hand*(.09+1.13*Math.clamp((v.u-.31)/.63,0,1));"
    "v.y=.136+(1.71+.24*v.q)*v.arc;"
    "v.z=-.42+.28*Math.sin(v.a);"
    "v.turn=v.hand*(71-155*v.u);"
    "v.frame=(v.u<0.31?0:(v.u<0.53?1:(v.u<0.81?2:(v.u<0.94?3:4))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.2):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:sluice_fountain",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/sluice_fountain"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.823
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 48
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.45-v.emitter_age"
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
            },
            "minecraft:particle_appearance_lighting": {}
        }
    }
}
