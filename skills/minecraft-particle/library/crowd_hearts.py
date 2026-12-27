"""하트 떼창 · 객석 아래부터 빨강과 노랑 하트가 크고 작게 한꺼번에 떠올라 같은 박자에 두근거립니다."""
from pixels import sprite, strip

TAGS = ['drift']
PREVIEW = {'width': 3.25, 'height': 3.15, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.33}
SECONDS = 4.66
COLORS = {'a': '8b224a', 'b': 'cc3c58', 'c': 'ff7982', 'd': 'ffa687', 'e': 'ffe2a9', 'g': 'ffda4c', 'x': 'ffa645'}
TILES = [
    (2, 3, """
.c.c.
dcccb
.bba.
..a..
"""),
    (1, 2, """
.dd.dd.
cedcccb
cc...bb
.b..ba.
..aba..
...a...
"""),
    (1, 2, """
.gg.gg.
geggggx
gg...xx
.x..xg.
..xxx..
...x...
"""),
    (2, 3, """
.g.g.
geggx
.xxx.
..x..
"""),
    (2, 4, """
d...d
.c.b.
"""),
    (2, 4, """
g...g
.x.x.
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.19-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,8);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.477+.092*v.q);"
    "v.d=1.382;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.x=.331*(v.j-4)+.114*Math.sin(v.a+266*v.u);"
    "v.y=.123+(.926+.629*v.q)*v.e+.14*Math.sin(855*v.t);"
    "v.z=.298*Math.cos(v.a);"
    "v.turn=11*Math.sin(v.a+313*v.u);"
    "v.frame=v.u<.16?3*Math.mod(v.j,2):v.u<.79?1+Math.mod(v.j,2):4+Math.mod(v.j,2);"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?((.726+.239*v.q)*(1+.197*Math.sin(837*v.t))):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:crowd_hearts",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/crowd_hearts"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.473
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 27
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.19-v.emitter_age"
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
                    "texture_height": 60,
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
