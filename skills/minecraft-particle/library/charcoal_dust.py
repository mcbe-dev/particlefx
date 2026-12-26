"""검은 화약 튐 · 총탄이 닿은 자리에 불빛이 순간적으로 맺히고 숯가루가 흰 연기를 뚫고 바깥으로 흩어집니다."""
# Spawn at the exact hit point. PREVIEW.floor gives the display height only.
from pixels import sprite, strip

TAGS = ['cloud', 'burst']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 1.08, 'every': 1.29}
SECONDS = 2.58
COLORS = {'k': '34243c', 'a': '77304a', 'b': 'c14040', 'c': 'ff7337', 'd': 'ffb833', 'e': 'fff195', 'f': 'fffff7', 'g': '626276', 'x': '9695a1', 'y': 'd0ced1', 'z': 'f1efe4'}
TILES = [
    (2, 2, """
.ef.
ede
cba.
"""),
    (1, 2, """
.zyy.
yygx
gxca
"""),
    (1, 2, """
.ygx.
x..gg
.a..a
"""),
    (2, 3, """
.gg.
akk.
"""),
    (1, 3, """
.a..k
"""),
    (1, 3, """
.g...x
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
    "v.time=v.t-(0);"
    "v.d=.55+.33*v.r;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.sa*(.23+.49*v.q)*v.e;"
    "v.y=.33*v.s*v.ca+(v.r<.42?.41:-.49)*v.u*v.u;"
    "v.z=.21+.42*v.q*v.u;"
    "v.turn=v.ca*193*v.u;"
    "v.frame=v.u<.11?0:(v.r<.42?(v.u<.34?1:(v.u<.66?2:5)):(v.u<.51?3:4));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.74+.31*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:charcoal_dust",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/charcoal_dust"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.773
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 15
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": 1.15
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
