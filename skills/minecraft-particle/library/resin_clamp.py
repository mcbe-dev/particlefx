"""수액 조임 · 명중점 양쪽에서 늘어난 수액 줄이 꼬여 끈끈한 덩어리로 굳고 여분만 아래로 떨어집니다."""
# Spawn at the exact hit point. PREVIEW.floor gives the display height only.
from pixels import sprite, strip

TAGS = ['burst', 'trail']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 1.08, 'every': 1.94}
SECONDS = 3.88
COLORS = {'k': '3e2427', 'a': '754132', 'b': 'ae6231', 'c': 'de933c', 'd': 'fac855', 'e': 'fff3a0', 'f': 'ffffff'}
TILES = [
    (1, 3, """
.edca.
cba...
"""),
    (1, 3, """
.eedc.
dcbaa.
"""),
    (1, 2, """
.edde.
dccbaa
bbaaa.
"""),
    (2, 3, """
.cb.
ba.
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
    "v.birth=1.8-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,11);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.time=v.t-(.14+.105*v.i);"
    "v.d=0.87;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.l=1-v.u;"
    "v.drip=v.i>3?Math.max(0,(v.u-.54)/.46):0;"
    "v.x=v.hand*(.71*v.l*v.l+.13*v.e);"
    "v.y= .34*Math.sin(37*v.i+267*v.u)*v.l-.68*v.drip;"
    "v.z=.18*v.s;"
    "v.turn=v.hand*76*v.l;"
    "v.frame=(v.u<0.16?0:(v.u<0.39?1:(v.u<0.59?2:(v.u<0.81?3:4))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.03):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:resin_clamp",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/resin_clamp"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.623
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 36
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.8-v.emitter_age"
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
