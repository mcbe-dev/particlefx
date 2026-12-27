"""진땀 폭발 · 이마에 맺혀 떨리던 커다란 땀이 튕겨 나가며 관자놀이 너머로 세 방울씩 갈라집니다."""
from pixels import sprite, strip

TAGS = ['burst', 'drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.932}
SECONDS = 3.864
COLORS = {'b': '406b96', 'c': '68adce', 'd': '99e2e8', 'e': 'd4fcf8', 'f': 'ffffff'}
TILES = [
    (2, 2, """
.de.
dec.
.cb.
"""),
    (2, 1, """
.de.
.ed.
dfdc
dccb
.bb.
"""),
    (2, 2, """
.d.
dec
.cc
"""),
    (2, 2, """
.ed
dc.
b..
"""),
    (3, 3, """
d.
.b
"""),
    (3, 3, """
c
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.792-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,6);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(v.j==0?.071:.603+.037*v.i);"
    "v.d=v.j==0?.594:.674+.121*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.x=v.j==0?-.217+.023*Math.sin(2017*v.u):v.hand*(.244+.583*v.e*Math.cos(36*(Math.floor((v.j-1)/2)-1)));"
    "v.y=v.j==0?1.773-.074*v.u:1.73+.521*v.e*Math.sin(36*(Math.floor((v.j-1)/2)-1))-.361*v.u*v.u;"
    "v.z=0.239;"
    "v.turn=v.j==0?0:v.hand*(47+103*v.u);"
    "v.frame=v.j==0?(v.u<.28?0:v.u<.77?1:2):v.u<.36?2:v.u<.69?3:v.u<.91?4:5;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(v.j==0?.927:.691):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:sweat_fan",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/sweat_fan"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.373
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 21
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.792-v.emitter_age"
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
