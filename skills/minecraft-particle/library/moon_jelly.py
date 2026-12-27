"""해파리의 인도 · 투명한 종 모양의 해파리가 양옆을 오르내리며 팔꿈치에서 머리 위까지 헤엄쳐 올라옵니다."""
# Spawn at the receiving entity’s feet. Supply its facing as variable.yaw.
from pixels import sprite, strip

TAGS = ['creature', 'glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.31}
SECONDS = 4.62
COLORS = {'k': '211736', 'a': '452b71', 'b': '6652a1', 'c': '9072d2', 'd': 'b3a2ff', 'e': 'deccff', 'f': 'fdf6ff', 'g': '2c97b4', 'x': '6adee9', 'y': 'c1ffff'}
TILES = [
    (1, 2, """
..xyyx.
.yxxxxg
yggdggg
.gdcdg.
..c.c..
..d..e.
"""),
    (2, 2, """
...y..
.yxyx.
.xxxg.
gddcdg
.c..d.
.d..c.
"""),
    (1, 2, """
..yyyy..
.yxxxxg.
xxxddddg
.g..gc..
.c..d...
"""),
    (2, 4, """
d..x.g
c..e..
"""),
    (2, 4, """
.x..d
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.17-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,3);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.time=v.t-(.17+.31*v.i);"
    "v.d=1.39;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.angle=642*v.u+79*v.i;"
    "v.x=v.hand*(.63+.21*Math.sin(v.angle));"
    "v.y=.87+1.27*v.e+.19*Math.sin(v.angle);"
    "v.z=.28+.24*Math.cos(v.angle);"
    "v.turn=v.hand*17*Math.sin(v.angle);"
    "v.frame=v.u<.73?Math.mod(Math.floor(v.u*14),3):(v.u<.89?3:4);"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(.91-.13*v.i):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:moon_jelly",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/moon_jelly"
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
                    "0.3125*v.size",
                    "0.3125*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 10,
                    "texture_height": 50,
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
