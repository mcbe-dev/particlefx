"""샘물 발견 · 자갈 틈에서 작은 물줄기들이 솟아나고 물가에 닿은 끝이 하얗게 부서집니다."""
from pixels import sprite, strip

TAGS = ['drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.33}
SECONDS = 4.66
COLORS = {'k': '172f58', 'a': '216298', 'b': '308ec2', 'c': '51c1df', 'd': '8ae4f0', 'e': 'bff8fa', 'f': 'f3ffff'}
TILES = [
    (2, 3, """
.cc.
bbb.
"""),
    (2, 2, """
.ed.
.db.
.bb.
"""),
    (2, 2, """
.fd.
.eb.
.dc.
.cb.
"""),
    (1, 2, """
.fd..
..ed.
...c.
"""),
    (1, 2, """
f..d.
.dec.
..ba.
"""),
    (1, 3, """
.d..c
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.21-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,14);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.08+.081*v.j);"
    "v.d=.71+.12*v.r;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.arc=4*v.u*(1-v.u);"
    "v.x=v.hand*(.046+(.33+.21*v.q)*v.u*v.u);"
    "v.y=.09+(.21+.48*v.q)*v.arc;"
    "v.z=.22*Math.sin(v.a)+.43*v.u;"
    "v.turn=v.hand*(11-43*v.u);"
    "v.frame=(v.u<0.09?0:(v.u<0.25?1:(v.u<0.54?2:(v.u<0.8?3:(v.u<0.92?4:5)))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(.72+.16*v.r):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:spring_seep",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/spring_seep"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.773
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 45
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.21-v.emitter_age"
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
            },
            "minecraft:particle_appearance_lighting": {}
        }
    }
}
