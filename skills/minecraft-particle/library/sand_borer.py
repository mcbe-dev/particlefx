"""모래 송곳 관통 · 중심을 파고든 모래가 고깔처럼 좁아지며 충돌점 뒤로 새어 나갑니다."""
# Spawn at the exact hit point. PREVIEW.floor gives the display height only.
from pixels import sprite, strip

TAGS = ['burst', 'trail']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 1.08, 'every': 1.47}
SECONDS = 2.94
COLORS = {'k': '3e2427', 'a': '754132', 'b': 'ae6231', 'c': 'de933c', 'd': 'fac855', 'e': 'fff3a0', 'f': 'ffffff'}
TILES = [
    (1, 3, """
.dccb.
ccbaa
"""),
    (1, 3, """
.eedc.
dcbba.
"""),
    (1, 3, """
.dc..a
c...b
"""),
    (2, 3, """
b..a
"""),
    (3, 3, """
a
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
    "v.time=v.t-(0.05);"
    "v.d=.69+.34*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.l=1-v.u;"
    "v.angle=v.a+289*v.u;"
    "v.rad=.66*v.l*v.l+.09;"
    "v.x=Math.cos(v.angle)*v.rad;"
    "v.y=Math.sin(v.angle)*v.rad;"
    "v.z=-.61+1.41*v.u;"
    "v.turn=v.angle+90;"
    "v.frame=(v.u<0.16?0:(v.u<0.39?1:(v.u<0.57?2:(v.u<0.78?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.74+.26*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:sand_borer",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/sand_borer"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.973
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 19
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": 1.33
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
