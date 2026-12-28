"""마찰 예열 · 양손 사이를 짧게 왕복하는 불꽃이 점차 밝아지다 마지막 한 번 길게 튑니다."""
from pixels import sprite, strip

TAGS = ['burst', 'glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.72, 'body': True, 'floor': 0, 'every': 1.57}
SECONDS = 3.14
COLORS = {'k': '34243c', 'a': '77304a', 'b': 'c14040', 'c': 'ff7337', 'd': 'ffb833', 'e': 'fff195', 'f': 'fffff7'}
TILES = [
    (2, 2, """
.c.
dcb
.a.
"""),
    (2, 2, """
.ed.
efe.
db..
"""),
    (1, 2, """
..f..
.ef..
eefe.
.d...
"""),
    (2, 3, """
.e..
d...
"""),
    (3, 3, """
b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.43-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,9);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.sa=Math.sin(v.a);"
    "v.time=v.t-(.09+.067*v.j);"
    "v.d=0.48;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.x=.49*Math.sin(62*v.j)+v.sa*v.u*v.u*(.32+.08*v.j);"
    "v.y=1.05+.32*v.s*v.q-.49*v.u*v.u;"
    "v.z=1.01+.41*v.q*v.u;"
    "v.turn=v.sa*58*v.u;"
    "v.frame=v.u<.27?(v.j<3?0:(v.j<7?1:2)):(v.u<.64?3:4);"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.7+.039*v.j):0;"
    "v.x=v.x*.73;"
    "v.y=1.68+(v.y-1.68)*.73;"
    "v.z=v.z*.73;"
    "v.size=v.size*.73;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:armor_sparkline",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/armor_sparkline"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.523
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 30
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.43-v.emitter_age"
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
