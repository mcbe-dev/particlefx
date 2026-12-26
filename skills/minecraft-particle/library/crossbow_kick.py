"""쇠뇌 반동 · 발사 순간 쇠뇌 양끝에서 짧은 강철 불티가 튕기며 반동을 따라 손 쪽으로 휘어집니다."""
from pixels import sprite, strip

TAGS = ['burst', 'glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.75, 'body': True, 'floor': 0, 'every': 1.14}
SECONDS = 2.28
COLORS = {'k': '3e2427', 'a': '754132', 'b': 'ae6231', 'c': 'de933c', 'd': 'fac855', 'e': 'fff3a0', 'f': 'ffffff', 'g': '8e9db2', 'x': 'd3ecf1'}
TILES = [
    (1, 1, """
.fx.
xeg.
gg..
"""),
    (1, 1, """
.fe.
xg..
a...
"""),
    (1, 2, """
.x.
g..
"""),
    (2, 2, """
g
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 6, 6)


UPDATE = (
    "v.j=v.particle_random_1*20;"
    "v.t=v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.ca=Math.cos(v.a);"
    "v.sa=Math.sin(v.a);"
    "v.r=v.particle_random_2;"
    "v.time=v.t-(.02*v.r);"
    "v.d=.39+.22*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.sa*.59*v.e;"
    "v.y=1.12+.23*v.ca*v.s-.32*v.u*v.u;"
    "v.z=1.47-.54*v.e+.23*v.sa*v.s;"
    "v.turn=v.ca*109*v.u;"
    "v.frame=(v.u<0.16?0:(v.u<0.37?1:(v.u<0.74?2:3)));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.76+.24*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:crossbow_kick",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/crossbow_kick"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.423
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 8
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": 1.0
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
                    "0.1875*v.size",
                    "0.1875*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 6,
                    "texture_height": 24,
                    "uv": [
                        "v.flip<0?6:0",
                        "6*v.frame"
                    ],
                    "uv_size": [
                        "6*v.flip",
                        6
                    ]
                }
            }
        }
    }
}
