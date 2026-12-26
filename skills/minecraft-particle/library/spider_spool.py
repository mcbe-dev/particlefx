"""실뭉치 탄착 · 하얀 실뭉치가 손에서 날아가 적 앞에서 풀리며 여덟 방향으로 서로 다른 길이의 실끝을 뻗습니다."""
from pixels import sprite, strip

TAGS = ['burst', 'trail']
PREVIEW = {'width': 5.65, 'height': 3.85, 'focus_z': 1.68, 'body': True, 'floor': 0, 'every': 1.89}
SECONDS = 3.78
COLORS = {'k': '212537', 'a': '424361', 'b': '657191', 'c': '92aed1', 'd': 'b8e3e4', 'e': 'e6fffa', 'f': 'ffffff'}
TILES = [
    (3, 3, """
.fe.
efdc
dcc.
"""),
    (2, 3, """
.eeed.
edcfdd
cefdcd
.dcbb.
"""),
    (1, 3, """
..e.....
.deee...
e...cd..
.....dbc
"""),
    (2, 3, """
.d....
.cdcc.
.....a
"""),
    (2, 4, """
.c..a.
"""),
    (4, 4, """
b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=1.75-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,7);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.ca=Math.cos(v.a);"
    "v.sa=Math.sin(v.a);"
    "v.time=v.t-(.45);"
    "v.d=1.03;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.l=1-v.u;"
    "v.fan=Math.max(0,2.32*v.u-1.32);"
    "v.x=.31*v.l+.77*v.sa*v.fan;"
    "v.y=1.06+.17*v.s+.68*v.ca*v.fan;"
    "v.z=.71+2.48*Math.min(1,v.u*1.78)+.26*v.fan*v.q;"
    "v.turn=v.u<.56?456*v.u:v.a-90;"
    "v.frame=(v.u<0.1?0:(v.u<0.55?1:(v.u<0.72?2:(v.u<0.88?3:(v.u<0.94?4:5)))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:spider_spool",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/spider_spool"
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
                "max_lifetime": "1.75-v.emitter_age"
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
