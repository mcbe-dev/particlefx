"""모래늪 삼키기 · 모래 늪의 가장자리부터 안으로 쓸려 간 모래가 중심에서 잠깐 솟구쳤다가 가라앉습니다."""
# Spawn at the exact surface impact coordinates.
from pixels import sprite, strip

TAGS = ['burst', 'trail']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.06}
SECONDS = 4.12
COLORS = {'k': '352437', 'a': '6e4942', 'b': '976a4f', 'c': 'bc956e', 'd': 'dfbb84', 'e': 'f3dbb4', 'f': 'fff5ea'}
TILES = [
    (1, 3, """
.eedd..
ddccbaa
...bba.
"""),
    (1, 3, """
..ddc..
dcbbaac
.b..a..
"""),
    (2, 4, """
.d..b
ccb..a
"""),
    (2, 4, """
.c..a
b...a
"""),
    (3, 4, """
a..b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.j=v.particle_random_1*20;"
    "v.t=v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.sa=Math.sin(v.a);"
    "v.r=v.particle_random_2;"
    "v.time=v.t-(.29*v.r);"
    "v.d=1.31;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.l=1-v.u;"
    "v.turn=v.a+123*v.e;"
    "v.up=Math.max(0,2*v.u-1);"
    "v.rad=.12+1.11*v.l;"
    "v.x=Math.cos(v.turn)*v.rad;"
    "v.y=.14+.21*v.q*v.s+.71*v.q*Math.sin(180*v.up);"
    "v.z=Math.sin(v.turn)*v.rad;"
    "v.turn=v.sa*97*v.up;"
    "v.frame=(v.u<0.18?0:(v.u<0.36?1:(v.u<0.58?2:(v.u<0.88?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.03):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:dune_swallow",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/dune_swallow"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.923
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 18
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": 1.92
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
            }
        }
    }
}
