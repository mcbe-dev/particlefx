"""용맥 흡수 · 전방에서 흘러든 금빛 기운과 청록빛 기운이 양손을 엇갈려 감으며 작은 빛을 남깁니다."""
from pixels import sprite, strip

TAGS = ['orbit', 'glow']
PREVIEW = {'width': 5.94, 'height': 3.85, 'focus_z': 1.82, 'body': True, 'floor': 0, 'every': 2.09}
SECONDS = 4.18
COLORS = {'k': '223136', 'a': '1b5959', 'b': '168e79', 'c': '31d5a2', 'd': '95fba9', 'e': 'e7ffbd', 'f': 'fffff6', 'g': 'd48c35', 'x': 'ffd15c', 'y': 'fff9bd'}
TILES = [
    (1, 3, """
.edc.
dcbaa
"""),
    (1, 3, """
.yxxg.
xxggba
"""),
    (1, 3, """
..efe.
eedcba
"""),
    (2, 3, """
.yx.
xgg.
"""),
    (2, 3, """
d..b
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
    "v.birth=1.95-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,13);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.time=v.t-(.13+.106*v.i);"
    "v.d=0.91;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.l=1-v.u;"
    "v.theta=471*v.u+9*v.i;"
    "v.x=v.hand*(.71*Math.cos(v.theta)*v.l-.41*v.e);"
    "v.y=1.17+v.hand*.49*Math.sin(v.theta)*v.l;"
    "v.z=3.61-2.44*v.e;"
    "v.turn=v.hand*v.theta;"
    "v.frame=v.hand>0?(v.u<.36?0:(v.u<.61?2:4)):(v.u<.41?1:(v.u<.71?3:5));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.03):0;"
    "v.reach=(.66+.34*v.l*v.l);"
    "v.x=v.x*v.reach;"
    "v.y=1.68+(v.y-1.68)*v.reach;"
    "v.z=v.z*v.reach;"
    "v.size=v.size*v.reach;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:dragon_current",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/dragon_current"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.723
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 42
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.95-v.emitter_age"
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
