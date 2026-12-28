"""회전 물살 · 오른팔을 바깥쪽으로 감아 올리며 모은 물줄기가 앞을 돌아 반대쪽으로 길게 퍼집니다."""
from pixels import sprite, strip

TAGS = ['trail', 'burst']
PREVIEW = {'width': 4.57, 'height': 3.85, 'focus_z': 1.16, 'body': True, 'floor': 0, 'every': 2.12}
SECONDS = 4.24
COLORS = {'k': '182644', 'a': '285078', 'b': '287ea7', 'c': '27bed0', 'd': '72eef1', 'e': 'c5fbfc', 'f': 'f8ffff'}
TILES = [
    (2, 3, """
.ed.
dca.
"""),
    (1, 2, """
.eedc
edcba
.aba.
"""),
    (1, 2, """
.efde.
dd..ca
b..ba.
"""),
    (1, 3, """
.d..e
c..a.
"""),
    (3, 3, """
d
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.98-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,12);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.sa=Math.sin(v.a);"
    "v.time=v.t-(.08+.055*v.j);"
    "v.d=0.9;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.l=1-v.u;"
    "v.lash=Math.max(0,2.12*v.u-1.12);"
    "v.x=.43*v.l+.38*v.l*Math.sin(391*v.u)-1.17*v.lash;"
    "v.y=1.08+.31*v.l*Math.cos(391*v.u)+.23*v.sa*v.lash;"
    "v.z=1.14+.73*v.s+.84*v.lash;"
    "v.turn=38-184*v.u;"
    "v.frame=(v.u<0.14?0:(v.u<0.47?1:(v.u<0.68?2:(v.u<0.84?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.81+.32*v.q):0;"
    "v.reach=(.55+.21*v.lash);"
    "v.x=v.x*v.reach;"
    "v.y=1.68+(v.y-1.68)*v.reach;"
    "v.z=v.z*v.reach;"
    "v.size=v.size*v.reach;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:rolling_dew",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/rolling_dew"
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
                "max_lifetime": "1.98-v.emitter_age"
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
            }
        }
    }
}
