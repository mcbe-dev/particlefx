"""뜨거운 입김 · 입가 아래에서 내뿜은 짧은 숨에 불티가 섞였다가 끝부분에 남은 회색 연기가 위쪽으로 휘어집니다."""
from pixels import sprite, strip

TAGS = ['cloud', 'glow']
PREVIEW = {'width': 5.16, 'height': 3.85, 'focus_z': 1.44, 'body': True, 'floor': 0, 'every': 1.81}
SECONDS = 3.62
COLORS = {'k': '34243c', 'a': '77304a', 'b': 'c14040', 'c': 'ff7337', 'd': 'ffb833', 'e': 'fff195', 'f': 'fffff7', 'g': '795d5c', 'x': '9a8681', 'y': 'c7b7aa'}
TILES = [
    (2, 3, """
.yx.
xgg.
"""),
    (2, 2, """
.xg.
ggdc
.cb.
"""),
    (1, 2, """
.ede.
.eecb
cgca.
"""),
    (1, 2, """
.ygdg.
xg..ca
g..aa.
"""),
    (1, 3, """
..xg.
x...g
"""),
    (1, 3, """
y...g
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
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.ca=Math.cos(v.a);"
    "v.sa=Math.sin(v.a);"
    "v.r=v.particle_random_2;"
    "v.time=v.t-(.32*v.r);"
    "v.d=.79+.31*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.x=.12*v.sa+.54*v.sa*v.u;"
    "v.y=1.41-.24*v.s+.43*v.u*v.u+.22*v.ca*v.u;"
    "v.z=.82+(1.39+.75*v.r)*v.u;"
    "v.turn=v.ca*129*v.u;"
    "v.frame=(v.u<0.14?0:(v.u<0.29?1:(v.u<0.47?2:(v.u<0.64?3:(v.u<0.89?4:5)))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.72+.44*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:ash_breath",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/ash_breath"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.873
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 17
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": 1.67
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
