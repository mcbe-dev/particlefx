"""반딧불 길잡이 · 갈림길 바닥에서 불빛 세 마리가 날개를 펴고 진행 방향으로 지그재그 날아갑니다."""
from pixels import sprite, strip

TAGS = ['creature', 'trail', 'glow']
PREVIEW = {'width': 5.55, 'height': 3.85, 'focus_z': 1.63, 'body': True, 'floor': 0, 'every': 2.44}
SECONDS = 4.88
COLORS = {'k': '142330', 'a': '15514c', 'b': '1e8466', 'c': '23ba7d', 'd': '68ed99', 'e': 'd7ffaf', 'g': 'fef896', 'x': 'f8b32e'}
TILES = [
    (2, 2, """
..x.
.gd.
.cb.
"""),
    (2, 1, """
d..d
ebbe
.kg.
.gx.
.xa.
"""),
    (2, 2, """
..k.
ebbe
.gx.
.xa.
"""),
    (1, 2, """
.dbd.
.ekb.
..gx.
..xa.
"""),
    (2, 2, """
.g.
gxg
.x.
"""),
    (2, 3, """
.x.
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.3-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,2);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.a=137.51*v.j;"
    "v.time=v.t-(.08+.24*v.j);"
    "v.d=1.45;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.x=v.hand*(.27+.22*Math.sin(700*v.u+v.a));"
    "v.y=.15+.69*v.e+.16*Math.sin(534*v.u+v.a)+.37*v.u*v.u;"
    "v.z=.6+2.7*v.u;"
    "v.turn=0;"
    "v.frame=v.u<.09?0:v.u<.8?1+Math.mod(Math.floor(22*v.u),3):v.u<.92?4:5;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:lantern_bug",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/lantern_bug"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.173
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 9
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.3-v.emitter_age"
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
