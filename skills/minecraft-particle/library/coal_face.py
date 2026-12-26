"""석탄 분진 · 석탄을 캔 손에서 검은 가루가 한 차례 퍼지고 굵은 석탄 알갱이가 발치에 떨어집니다."""
from pixels import sprite, strip

TAGS = ['cloud']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.53}
SECONDS = 3.06
COLORS = {'k': '141219', 'a': '24212b', 'b': '35313d', 'c': '4e4951', 'd': '756c72', 'e': 'a09a95', 'f': 'ccccc8'}
TILES = [
    (2, 2, """
db.
bba
ak.
"""),
    (1, 2, """
.cbb.
babka
.akaa
"""),
    (1, 2, """
..cb.
ab..a
..ka.
"""),
    (1, 3, """
.b..a
a..k.
"""),
    (2, 3, """
b..a
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.j=v.particle_random_1*20;"
    "v.t=v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.23*v.particle_random_2);"
    "v.d=.8+.16*v.particle_random_3;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.arc=4*v.u*(1-v.u);"
    "v.x=.41+(.18+.38*v.r)*v.e*Math.cos(v.a);"
    "v.y=.08+.79*(1-v.u*v.u)+.16*v.arc+(v.q>.52?.75*v.u*v.u:0);"
    "v.z=.26+.59*v.e*Math.sin(v.a);"
    "v.turn=v.a+99*v.u;"
    "v.frame=v.q>.52?(v.u<.18?0:(v.u<.34?1:(v.u<.55?2:(v.u<.81?3:4)))):(v.u<.65?0:4);"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.7+.24*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:coal_face",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/coal_face"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.05
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 13
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": 1.41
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
                    "texture_height": 40,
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
