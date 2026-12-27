"""화해 · 서로 등진 반쪽 하트가 가슴 앞에서 조심스럽게 맞붙고 금이 사라진 자리에 작은 별이 뜹니다."""
from pixels import sprite, strip

TAGS = ['glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.14}
SECONDS = 4.28
COLORS = {'a': '8b224a', 'b': 'cc3c58', 'c': 'ff7982', 'd': 'ffa687', 'e': 'ffe2a9', 'f': 'fffbf4', 'g': 'ffda53'}
TILES = [
    (3, 2, """
.cc.
cedb
bcca
.bba
..bb
..a.
"""),
    (3, 2, """
.dd.
cedb
cccb
.bbb
..ba
...a
"""),
    (3, 2, """
.ec.
cfcc
cccb
.bbb
..bb
...a
"""),
    (1, 2, """
.dd.dd.
cecdcdb
ccccccb
.cbbbb.
..bbb..
...a...
"""),
    (3, 3, """
.g.
gfg
.g.
"""),
    (3, 4, """
e..d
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
    "v.birth=2.0-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,3);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.time=v.t-(v.j<2?.109:v.j==2?.971:1.037);"
    "v.d=v.j<2?.863:v.j==2?.811:.522;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.j<2?v.hand*(.116+.32*(1-v.e)):v.j==2?0:.18*v.e;"
    "v.y=v.j<2?1.237-.08*v.s:v.j==2?1.237+.083*v.s:1.24+.298*v.e;"
    "v.z=v.j==3?.353:.254;"
    "v.turn=v.j<2?v.hand*31*(v.e-1):0;"
    "v.frame=v.j<2?(v.u<.42?0:v.u<.81?1:2):v.j==2?(v.u<.84?3:6):v.u<.57?4:5;"
    "v.flip=v.j<2?v.hand:1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:heart_mend",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/heart_mend"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.223
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 12
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.0-v.emitter_age"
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
