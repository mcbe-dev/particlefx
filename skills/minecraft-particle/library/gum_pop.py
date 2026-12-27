"""풍선껌 터짐 · 입 앞에 분홍색 풍선껌이 천천히 부풀다 한쪽이 먼저 터지고 볼에 붙은 껌이 짧게 늘어집니다."""
from pixels import sprite, strip

TAGS = ['burst', 'icon']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.89}
SECONDS = 3.78
COLORS = {'a': '8b224a', 'b': 'cc3c58', 'c': 'ff7982', 'd': 'ffa687', 'e': 'ffe2a9', 'f': 'fffbf4'}
TILES = [
    (5, 5, """
ec
cb
"""),
    (3, 4, """
.edd.
edccc
dccbb
.bba.
"""),
    (2, 2, """
..eed..
.feedc.
efeddcb
edddccb
dcccbbb
.bbcba.
..aaa..
"""),
    (1, 2, """
...eee...
.efdeddc.
efeedddcc
efdddcccb
ddddccccb
dcccccbbb
.cbbbbba.
..aaaaa..
"""),
    (1, 3, """
.eed..d..
e......d.
.........
c.......b
.b..b...a
"""),
    (4, 4, """
..c.
.db.
..b.
"""),
    (5, 5, """
cb
b.
"""),
    (5, 5, """
b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 12, 12)


UPDATE = (
    "v.birth=1.75-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,2);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.time=v.t-(v.j==0?.082:.93);"
    "v.d=v.j==0?.98:.57;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.x=v.j==0?0:v.hand*(.18+.039*v.e);"
    "v.y=v.j==0?1.48:1.52-.17*v.u;"
    "v.z=v.j==0?.28+.19*v.e:.241;"
    "v.turn=0;"
    "v.frame=v.j==0?(v.u<.19?0:v.u<.39?1:v.u<.66?2:v.u<.88?3:4):v.u<.46?5:v.u<.86?6:7;"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.87):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:gum_pop",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/gum_pop"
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
                "max_lifetime": "1.75-v.emitter_age"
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
                    "0.375*v.size",
                    "0.375*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 12,
                    "texture_height": 96,
                    "uv": [
                        "v.flip<0?12:0",
                        "12*v.frame"
                    ],
                    "uv_size": [
                        "12*v.flip",
                        12
                    ]
                }
            }
        }
    }
}
