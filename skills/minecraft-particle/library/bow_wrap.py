"""선물 포장 · 선물 상자 위로 두 가닥이 감겨 올라가고 매듭 위에 빨간 리본 고리가 만들어집니다."""
from pixels import sprite, strip

TAGS = ['icon']
PREVIEW = {'width': 3.25, 'height': 3.15, 'focus_z': 0.0, 'body': False, 'floor': 0.17, 'every': 1.8}
SECONDS = 3.6
COLORS = {'a': '8b224a', 'b': 'cc3c58', 'c': 'ff7982', 'd': 'ffa687', 'e': 'ffe2a9'}
TILES = [
    (2, 3, """
dcc
cbb
"""),
    (2, 3, """
ddd
cba
"""),
    (1, 2, """
.dd.
ecba
.ccba
..ba.
"""),
    (1, 1, """
.edc.
ea.ac
c..cb
.ccb.
..ab.
"""),
    (1, 1, """
.eed..
ed.ac.
c...bb
.bccca
..ba..
.ab...
"""),
    (1, 2, """
e...d
.c.b.
...a.
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.66-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,1);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.time=v.t-(0.12);"
    "v.d=1.18;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.x=v.hand*(.15+.24*(1-v.e));"
    "v.y=.07+.46*Math.min(1,v.u*2.3);"
    "v.z=.36*(1-v.e);"
    "v.turn=v.hand*(70*(1-v.e)-19);"
    "v.frame=(v.u<0.23?0:(v.u<0.4?1:(v.u<0.53?2:(v.u<0.65?3:(v.u<0.91?4:5)))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:bow_wrap",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/bow_wrap"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.123
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 6
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.66-v.emitter_age"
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
