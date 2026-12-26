"""웃음 터짐 · 웃음을 참던 캐릭터의 양 볼 옆에서 밝은 탄성이 세 박자로 튀고 마지막 박자에 눈가에서 작은 물방울이 맺힙니다."""
from pixels import sprite, strip

TAGS = ['burst']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.73}
SECONDS = 3.46
COLORS = {'b': 'b5651c', 'c': 'e69b23', 'd': 'ffd85b', 'e': 'fff6be', 'f': 'fffff3', 'g': '65dada', 'x': 'b8fbff'}
TILES = [
    (2, 2, """
ed
cb
"""),
    (1, 1, """
e...
.de.
..dc
.b..
"""),
    (1, 1, """
f...
.ee.
..dd
cc..
"""),
    (1, 2, """
e..d
..c.
"""),
    (2, 2, """
d
"""),
    (2, 2, """
xg
gg
"""),
    (2, 2, """
g
.g
"""),
    (2, 2, """
g
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 6, 6)


UPDATE = (
    "v.birth=1.59-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,7);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.time=v.t-(v.j<6?.08+.23*v.i:.72);"
    "v.d=v.j<6?.42:.58;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.hand*(v.j<6?.29+.32*v.e:.19+.27*v.u);"
    "v.y=v.j<6?1.47+.31*v.e:1.58+.09*v.s-.31*v.u*v.u;"
    "v.z=v.j<6?.11:.26;"
    "v.turn=v.hand*(9+22*v.u);"
    "v.frame=v.j<6?Math.min(4,Math.floor(v.u*5)):5+Math.min(2,Math.floor(v.u*3));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(v.j<6?.91:.69):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:loud_laugh",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/loud_laugh"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.423
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 24
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.59-v.emitter_age"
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
                    "texture_height": 48,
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
