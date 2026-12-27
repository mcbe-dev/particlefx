"""후방 분사 · 정면으로 짧은 화염이 빠진 직후 양옆의 배기구에서 나온 연기가 시전자 쪽으로 밀려납니다."""
from pixels import sprite, strip

TAGS = ['cloud', 'trail']
PREVIEW = {'width': 4.94, 'height': 3.85, 'focus_z': 1.34, 'body': True, 'floor': 0, 'every': 1.58}
SECONDS = 3.16
COLORS = {'k': '34243c', 'a': '77304a', 'b': 'c14040', 'c': 'ff7337', 'd': 'ffb833', 'e': 'fff195', 'f': 'fffff7', 'g': '6c6f76', 'x': '9ea6af', 'y': 'dddcd4'}
TILES = [
    (1, 3, """
.efde
edcba
"""),
    (1, 2, """
..fe.
efedb
cbaa.
"""),
    (1, 2, """
.xyg.
xxggb
gggaa
"""),
    (1, 2, """
..yxg.
xg..ga
g...ag
"""),
    (1, 3, """
.g..g
"""),
    (3, 3, """
g
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.44-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,8);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.time=v.t-(.08+.055*v.j);"
    "v.d=v.j==0?.36:.62;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.j==0?0:v.hand*(.21+.64*v.e);"
    "v.y=1.11+.23*v.s*v.q;"
    "v.z=v.j==0?1.14+1.73*v.u:1.37-.69*v.u;"
    "v.turn=v.hand*53*v.e;"
    "v.frame=v.j==0?(v.u<.31?1:0):(v.u<.29?2:(v.u<.63?3:(v.u<.86?4:5)));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(v.j==0?1.23:.91+.21*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:muzzle_blowback",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/muzzle_blowback"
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
                "max_lifetime": "1.44-v.emitter_age"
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
