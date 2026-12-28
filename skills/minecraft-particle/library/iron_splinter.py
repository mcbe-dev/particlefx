"""박힌 파편 · 살에 박힌 쇠 파편이 붉게 물들었다가 하나씩 빠져나오며 피 한 방울을 떨굽니다."""
# Spawn at the hit. PREVIEW.floor only raises the example above the grid.
from pixels import sprite, strip

TAGS = ['drift', 'burst']
PREVIEW = {'width': 4.14, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 1.19, 'every': 2.01}
SECONDS = 4.02
COLORS = {'k': '212537', 'a': '424361', 'b': '657191', 'c': '92aed1', 'd': 'b8e3e4', 'e': 'e6fffa', 'f': 'ffffff', 'g': 'c72a3f', 'x': 'ff654d'}
TILES = [
    (1, 1, """
..e.
.dc.
cb..
a...
"""),
    (1, 1, """
..e.
.dc.
cg..
g...
"""),
    (1, 1, """
..c.
.xg.
ga..
"""),
    (1, 1, """
.x.
gga
.a.
"""),
    (2, 2, """
.g
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 6, 6)


UPDATE = (
    "v.birth=1.87-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,4);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.ca=Math.cos(v.a);"
    "v.sa=Math.sin(v.a);"
    "v.time=v.t-(.12+.117*v.j);"
    "v.d=1.01;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.pop=Math.max(0,1.87*v.u-.87);"
    "v.x=.29*v.ca+.41*v.sa*v.pop;"
    "v.y=.26*v.sa-.81*v.pop*v.pop;"
    "v.z=-.56*v.pop;"
    "v.turn=v.u<.68?v.a:0;"
    "v.frame=(v.u<0.25?0:(v.u<0.47?1:(v.u<0.68?2:(v.u<0.89?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.02-.27*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:iron_splinter",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/iron_splinter"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.273
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 15
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.87-v.emitter_age"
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
                    "0.1875*v.size",
                    "0.1875*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 6,
                    "texture_height": 30,
                    "uv": [
                        "v.flip<0?6:0",
                        "6*v.frame"
                    ],
                    "uv_size": [
                        "6*v.flip",
                        6
                    ]
                }
            }
        }
    }
}
