"""진흙 방울 · 두꺼운 진흙막이 불룩 솟고 윗부분이 터지면서 테두리가 양옆으로 주저앉습니다."""
from pixels import sprite, strip

TAGS = ['burst']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 3.01}
SECONDS = 6.02
COLORS = {'k': '261e26', 'a': '513327', 'b': '8a502d', 'c': 'bb7141', 'd': 'df9e5b', 'e': 'ffd595', 'f': 'fff3ce'}
TILES = [
    (1, 8, """
.bcbba.
"""),
    (1, 6, """
..ddcc.
.dcbbc.
cbbaaab
"""),
    (1, 5, """
..dccc..
.ddbbcb.
cdbaaaab
bbaakkab
"""),
    (1, 5, """
.d....c.
.db..ba.
cba..aab
bbaakkab
"""),
    (1, 6, """
d......c
..b..a..
cbbaaaab
"""),
    (1, 8, """
b.a...a.
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.89-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,8);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.11+.16*v.j);"
    "v.d=1.14+.18*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=1.02*Math.cos(v.a);"
    "v.y=.014+0.25*(.8+.49*v.r);"
    "v.z=.88*Math.sin(v.a);"
    "v.turn=0;"
    "v.frame=(v.u<0.16?0:(v.u<0.32?1:(v.u<0.54?2:(v.u<0.65?3:(v.u<0.87?4:5)))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.8+.49*v.r):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:mud_blisters",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/mud_blisters"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.473
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 27
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.89-v.emitter_age"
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
            },
            "minecraft:particle_appearance_lighting": {}
        }
    }
}
