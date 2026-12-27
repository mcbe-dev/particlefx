"""앙코르 조명 · 양쪽에서 달려온 노란 불빛과 분홍 불빛이 발밑에서 스치며 하얗게 번진 뒤 공연자 뒤로 빠집니다."""
from pixels import sprite, strip

TAGS = ['glow', 'trail']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.85}
SECONDS = 3.7
COLORS = {'b': 'b5651c', 'c': 'e69b23', 'd': 'ffd85b', 'e': 'fff6be', 'f': 'fffff3', 'g': 'f86e8a', 'x': 'c44079'}
TILES = [
    (2, 3, """
bcdcb
cdedc
bcdcb
"""),
    (1, 3, """
.cdddc.
cefffec
.cdddc.
"""),
    (2, 3, """
xgggx
ggdgg
xgggx
"""),
    (1, 3, """
.xgggx.
ggeeegg
.xgggx.
"""),
    (1, 2, """
..eee..
.efffe.
efffffe
.efffe.
..eee..
"""),
    (2, 3, """
d...d
.e.e.
d...d
"""),
    (3, 4, """
c.b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=1.71-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,1);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.time=v.t-(0.12);"
    "v.d=1.32;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=v.hand*1.346*Math.cos(180*v.u);"
    "v.y=.021+.004*v.j;"
    "v.z=.47*Math.cos(193*v.u);"
    "v.turn=0-(v.yaw??0);"
    "v.frame=v.u<.18?2*v.j:v.u<.39?2*v.j+1:v.u<.58?4:v.u<.74?2*(1-v.j)+1:v.u<.9?5:6;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.96):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:encore_chase",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/encore_chase"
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
                "max_lifetime": "1.71-v.emitter_age"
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
                "facing_camera_mode": "direction_z",
                "uv": {
                    "texture_width": 10,
                    "texture_height": 70,
                    "uv": [
                        "v.flip<0?10:0",
                        "10*v.frame"
                    ],
                    "uv_size": [
                        "10*v.flip",
                        10
                    ]
                },
                "direction": {
                    "mode": "custom",
                    "custom_direction": [
                        0,
                        -1,
                        0
                    ]
                }
            }
        }
    }
}
