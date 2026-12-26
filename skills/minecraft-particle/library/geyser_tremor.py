"""간헐천 폭발 · 수면이 불룩해지며 작은 거품이 터진 뒤 세찬 물줄기가 수직으로 솟아오릅니다. 꼭대기에서 물방울이 흩어져 내려옵니다."""
from pixels import sprite, strip

TAGS = ['burst']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.71}
SECONDS = 5.42
COLORS = {'k': '172f58', 'a': '216298', 'b': '308ec2', 'c': '51c1df', 'd': '8ae4f0', 'e': 'bff8fa', 'f': 'f3ffff'}
TILES = [
    (1, 3, """
..eed..
.edcbd.
ccbaabb
"""),
    (1, 4, """
ee...e
.cdeda.
"""),
    (3, 3, """
.fe.
cddd
.bca
.bda
"""),
    (2, 3, """
.ef.d
ed.de
.bc..
"""),
    (2, 4, """
.e.c.
..d..
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.59-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,12);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(v.j<3?.1+.109*v.j:.47+.051*v.j);"
    "v.d=v.j<3?.58:1.29+.12*v.r;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.arc=4*v.u*(1-v.u);"
    "v.fly=Math.clamp((v.u-.31)/.69,0,1);"
    "v.x=v.hand*(.09+.136*v.r+.62*v.fly*v.fly);"
    "v.y=.089+(v.j<3?.1*v.s:(1.77+.76*v.q)*v.arc);"
    "v.z=.21*Math.sin(v.a)+.37*Math.sin(v.a)*v.fly;"
    "v.turn=27*v.hand*v.fly;"
    "v.frame=v.j<3?(v.u<.53?0:1):(v.u<.39?2:(v.u<.74?3:4));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(v.j<3?1.33:.89+.29*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:geyser_tremor",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/geyser_tremor"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.673
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 39
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.59-v.emitter_age"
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
