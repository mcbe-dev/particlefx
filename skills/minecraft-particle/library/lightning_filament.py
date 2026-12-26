"""피뢰침 방전 예고 · 피뢰침 양옆에서 짧은 보랏빛 전기 가닥이 안쪽으로 휘어 들며 하나의 밝은 점에 모입니다."""
from pixels import sprite, strip

TAGS = ['glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.29}
SECONDS = 4.58
COLORS = {'k': '212557', 'a': '37389a', 'b': '5f51ce', 'c': '9475ff', 'd': 'baa8ff', 'e': 'dddcff', 'f': 'ffffff'}
TILES = [
    (2, 3, """
.ed.
.ab.
"""),
    (1, 1, """
...e.
.dd..
..ec.
.c...
b....
"""),
    (1, 1, """
..f..
..de.
.fb..
.d...
b....
"""),
    (1, 1, """
..e..
.dfd.
efffe
.dfd.
..e..
"""),
    (1, 3, """
e..d.
..b..
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.17-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,6);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(v.j==0?1.24:.107+.109*v.j);"
    "v.d=v.j==0?.66:1.134-.109*v.j;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=v.j==0?0:v.hand*(.41+.18*v.r)*(1-v.u*v.u);"
    "v.y=v.j==0?1.31:1.31+(.22+.31*v.q)*Math.sin(180*v.u);"
    "v.z=v.j==0?0:.31*Math.cos(v.a)*(1-v.u);"
    "v.turn=v.j==0?0:v.hand*(7+36*v.u);"
    "v.frame=v.j==0?(v.u<.62?3:4):(v.u<.14?0:1+Math.mod(Math.floor(19*v.u),2));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(v.j==0?1.25:.86):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:lightning_filament",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/lightning_filament"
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
                "max_lifetime": "2.17-v.emitter_age"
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
