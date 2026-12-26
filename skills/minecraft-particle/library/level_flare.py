"""등급 돌파 · 새 등급을 얻은 순간 발치에서 시작한 금빛 선 두 가닥이 어깨를 타고 올라 머리 위에서 마주치며 한 점으로 터집니다."""
from pixels import sprite, strip

TAGS = ['trail', 'glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.84}
SECONDS = 3.68
COLORS = {'b': 'b5651c', 'c': 'e69b23', 'd': 'ffd85b', 'e': 'fff6be', 'f': 'fffff3'}
TILES = [
    (4, 4, """
d
cb
"""),
    (4, 2, """
e
d
d
c
b
"""),
    (3, 2, """
..f.
.efe
.ed.
.dc.
..b.
"""),
    (3, 3, """
.f.
efe
.e.
"""),
    (1, 1, """
...f...
...e...
..fef..
efefffe
..fef..
...e...
...d...
"""),
    (2, 3, """
e..d.
....e
.d..c
"""),
    (4, 4, """
d
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=1.7-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,2);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.time=v.t-(v.j<2?.11:.99);"
    "v.d=v.j<2?.89:.49;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.b=Math.clamp((v.u-.7)*3.333,0,1);"
    "v.x=v.j<2?v.hand*(.29+.37*v.s)*(1-v.b):0;"
    "v.y=v.j<2?.19+1.97*v.u:2.16+.19*v.e;"
    "v.z=.08;"
    "v.turn=v.j<2?v.hand*(11-42*v.b):0;"
    "v.frame=v.j<2?(v.u<.13?0:v.u<.69?1:v.u<.87?2:3):v.u<.21?3:v.u<.52?4:v.u<.79?5:6;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(v.j<2?1:1.31):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:level_flare",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/level_flare"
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
                "max_lifetime": "1.7-v.emitter_age"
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
                "facing_camera_mode": "lookat_xyz",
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
                }
            }
        }
    }
}
