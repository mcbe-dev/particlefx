"""뿌리 달이기 · 솥에 넣은 약뿌리가 빙글 돌아 가라앉고 그 자리에서 황갈색 거품이 군데군데 부풉니다."""
from pixels import sprite, strip

TAGS = ['cloud', 'orbit']
PREVIEW = {'width': 3.25, 'height': 3.15, 'focus_z': 0.0, 'body': False, 'floor': 0.75, 'every': 2.59}
SECONDS = 5.18
COLORS = {'a': '67422c', 'b': '9e6c42', 'c': 'c8985a', 'd': 'edc886', 'e': 'fff2c0', 'g': '8d461e', 'x': 'e9973f', 'y': 'ffdc82'}
TILES = [
    (2, 2, """
..d.
.dc.
cbba
b.a.
"""),
    (2, 2, """
.cd.
dbb.
.aba
"""),
    (2, 2, """
..e.
.egb
ggba
"""),
    (2, 2, """
.yd.
yxxg
.ga.
"""),
    (1, 2, """
.yyx.
x...g
g..gb
.bb..
"""),
    (2, 3, """
y..g
..g.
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
    "v.birth=2.45-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,6);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.09+.142*v.j);"
    "v.d=1.05+.19*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.r=Math.min(1,v.u/.41);"
    "v.b=v.a+139*v.r;"
    "v.x=(.21+.15*v.q)*Math.cos(v.b);"
    "v.y=.071+.27*(1-v.r)+.23*Math.max(0,v.u-.53);"
    "v.z=(.21+.15*v.q)*Math.sin(v.b);"
    "v.turn=v.u<.35?137*v.r:0;"
    "v.frame=v.u<.19?0:v.u<.31?1:v.u<.4?2:v.u<.56?3:v.u<.76?4:v.u<.91?5:6;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:bitter_root",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/bitter_root"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.373
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 21
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.45-v.emitter_age"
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
                    "texture_height": 56,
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
