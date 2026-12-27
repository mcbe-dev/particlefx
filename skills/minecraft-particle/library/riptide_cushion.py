"""낙하 구조 물기둥 · 발아래 겹겹이 받치던 물기둥이 납작하게 눌립니다. 눌린 물이 바깥으로 퍼졌다가 뒤집힌 파도처럼 솟습니다."""
from pixels import sprite, strip

TAGS = ['burst']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.23}
SECONDS = 4.46
COLORS = {'k': '172f58', 'a': '216298', 'b': '308ec2', 'c': '51c1df', 'd': '8ae4f0', 'e': 'bff8fa', 'f': 'f3ffff'}
TILES = [
    (2, 4, """
.feeeed.
ddceefcd
ccbbbcaa
"""),
    (1, 5, """
.feefefe.
cccbccbbc
"""),
    (2, 4, """
..ffee.
efccecd
dc..cbb
"""),
    (2, 5, """
.ed..ec
c...db.
"""),
    (3, 5, """
e....c
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 12, 12)


UPDATE = (
    "v.birth=2.11-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,11);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.115+.11*v.i);"
    "v.d=1.51-.051*v.i;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.press=Math.clamp((v.u-0)/.27,0,1);"
    "v.spread=Math.clamp((v.u-.21)/.32,0,1);"
    "v.curl=Math.sin(180*(Math.clamp((v.u-.43)/.57,0,1)));"
    "v.x=v.hand*(.161+1.12*v.spread-.31*v.curl);"
    "v.y=.139+.137*v.i*(1-v.press)+(.46+.59*v.q)*v.curl;"
    "v.z=.36*Math.cos(v.a);"
    "v.turn=0;"
    "v.frame=(v.u<0.24?0:(v.u<0.46?1:(v.u<0.74?2:(v.u<0.87?3:4))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.29):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:riptide_cushion",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/riptide_cushion"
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
                "max_lifetime": "2.11-v.emitter_age"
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
                    "0.375*v.size",
                    "0.375*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 12,
                    "texture_height": 60,
                    "uv": [
                        "v.flip<0?12:0",
                        "12*v.frame"
                    ],
                    "uv_size": [
                        "12*v.flip",
                        12
                    ]
                }
            },
            "minecraft:particle_appearance_lighting": {}
        }
    }
}
