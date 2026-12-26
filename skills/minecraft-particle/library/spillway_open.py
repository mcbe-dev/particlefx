"""수문 개방 · 수문 아래에서 가느다란 물줄기가 솟구쳐 앞으로 쏟아지고 땅에 닿은 곳에서 흰 포말로 흩어집니다."""
from pixels import sprite, strip

TAGS = ['trail']
PREVIEW = {'width': 4.06, 'height': 3.85, 'focus_z': 0.89, 'body': False, 'floor': 0, 'every': 2.47}
SECONDS = 4.94
COLORS = {'k': '172f58', 'a': '216298', 'b': '308ec2', 'c': '51c1df', 'd': '8ae4f0', 'e': 'bff8fa', 'f': 'f3ffff'}
TILES = [
    (2, 4, """
.edd.
.ccb.
"""),
    (2, 3, """
.eec.
.dcb.
.ecb.
.cb..
"""),
    (3, 2, """
.fe.
ddec
.deb
.cd.
.cb.
"""),
    (1, 3, """
f.e..d.
.cdfde.
dcbaacb
"""),
    (1, 4, """
e..d.c.
.c..b..
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.35-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,15);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.11+.064*v.j);"
    "v.d=.86+.14*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.run=Math.min(1,v.u/.71);"
    "v.hit=Math.clamp((v.u-.71)/.29,0,1);"
    "v.x=v.hand*(.18+.26*v.r+.17*v.hit);"
    "v.y=.098+(.29+.36*v.q)*4*v.run*(1-v.run)+.13*Math.sin(180*v.hit);"
    "v.z=.16+(1.03+.61*v.r)*v.run+.24*v.hit;"
    "v.turn=(1-v.run)*29*v.hand;"
    "v.frame=(v.u<0.09?0:(v.u<0.29?1:(v.u<0.7?2:(v.u<0.89?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.91+.21*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:spillway_open",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/spillway_open"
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
                "max_lifetime": "2.35-v.emitter_age"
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
