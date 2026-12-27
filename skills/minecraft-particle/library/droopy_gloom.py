"""시무룩 · 관자놀이에서 푸른 그늘 세 줄이 하나씩 길어지고 어깨 너머로 축 처집니다."""
from pixels import sprite, strip

TAGS = ['trail', 'drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.86}
SECONDS = 3.72
COLORS = {'k': '241f36', 'a': '45425e', 'c': '8c9bb3', 'g': '6c78ab', 'x': '404777'}
TILES = [
    (3, 3, """
cg
gx
"""),
    (3, 2, """
g
x
a
"""),
    (3, 1, """
g
x
x
a
k
"""),
    (3, 1, """
cg
.g
.x
.a
.k
.k
"""),
    (3, 2, """
x
a
k
"""),
    (3, 3, """
a.
.k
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
    "v.birth=1.72-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,2);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(.061+.128*v.j);"
    "v.d=1.07;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.x=-.182-.091*v.j-.102*v.u*v.u;"
    "v.y=1.791-.295*v.e-.212*v.u*v.u+.063*v.j;"
    "v.z=0.252;"
    "v.turn=-11+17*v.u;"
    "v.frame=(v.u<0.09?0:(v.u<0.22?1:(v.u<0.46?2:(v.u<0.65?3:(v.u<0.79?4:(v.u<0.91?5:6))))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1-.118*v.j):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:droopy_gloom",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/droopy_gloom"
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
                "max_lifetime": "1.72-v.emitter_age"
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
