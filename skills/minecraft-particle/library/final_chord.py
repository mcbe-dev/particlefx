"""마지막 화음 · 가슴 앞에서 묵직한 낮은음이 퍼지고 양어깨 위의 두 음이 동시에 울리며 은은한 금빛 잔향이 남습니다."""
from pixels import sprite, strip

TAGS = ['icon', 'glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.89}
SECONDS = 3.78
COLORS = {'a': '77391f', 'b': 'b5651c', 'd': 'ffd85b', 'e': 'fff6be', 'f': 'fffff3', 'g': '3aafab', 'x': '92fcef'}
TILES = [
    (2, 3, """
xxe
gaa
"""),
    (1, 1, """
..ed.
..ed.
eedb.
edba.
.aa..
"""),
    (1, 1, """
....e.
...de.
...db.
.eedb.
eddd..
.ba...
"""),
    (1, 1, """
...xxg
...xg.
...x..
.xxg..
xgg...
.aa...
"""),
    (1, 1, """
..f..
.efe.
efefe
.ede.
..d..
"""),
    (2, 3, """
e..d
"""),
    (3, 3, """
d
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.75-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,2);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.time=v.t-(v.j==0?.097:.39);"
    "v.d=v.j==0?1.33:1.02;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.j==0?0:v.hand*(.34+.28*v.e);"
    "v.y=v.j==0?1.01+.27*v.u:1.41+.61*v.e;"
    "v.z=0.314;"
    "v.turn=v.j==0?12*v.s:11*v.hand*v.s;"
    "v.frame=v.u<.14?0:v.u<.53?(v.j==0?2:3):v.u<.72?1:v.u<.81?4:v.u<.94?5:6;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:final_chord",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/final_chord"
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
