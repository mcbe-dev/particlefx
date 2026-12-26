"""공연 시작 종 · 공연자 머리 위에서 작은 종의 추가 좌우로 부딪히고 타격한 쪽에만 울림 표시가 납니다."""
from pixels import sprite, strip

TAGS = ['icon']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.74}
SECONDS = 3.48
COLORS = {'k': '241926', 'a': '77391f', 'b': 'b5651c', 'c': 'e69b23', 'd': 'ffd85b', 'e': 'fff6be'}
TILES = [
    (7, 8, """
.de.
.ba.
"""),
    (1, 2, """
................
.......de.......
......bccb......
.....ceeddc.....
.....dedcbc.....
.....ddcbba.....
....dcddcbba....
....dccbbbba....
....eeedddcb....
....aaaaaaak....
.......ed.......
.......ba.......
................
................
"""),
    (1, 2, """
................
.......de.......
......bccb......
.....ceeddc.....
..d..dedcbc.....
.d...ddcbba.....
c...dcddcbba....
c...dccbbbba....
.b..eeedddcb....
....aaaaaaak....
.....ed.........
.....ba.........
................
................
"""),
    (1, 2, """
................
.......de.......
......bccb......
.....ceeddc.....
.....dedcbc..d..
.....ddcbba...d.
....dcddcbba...c
....dccbbbba...c
....eeedddcb..b.
....aaaaaaak....
.........ed.....
.........ba.....
................
................
"""),
    (6, 7, """
e...d
..d..
...a.
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 18, 18)


UPDATE = (
    "v.t=v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(0);"
    "v.d=1.4;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.x=0;"
    "v.y=2.21+.04*v.s;"
    "v.z=0;"
    "v.turn=v.u<.75?18*Math.sin(1260*v.u):0;"
    "v.frame=v.u<.06?0:v.u<.75?2+Math.mod(Math.floor(7*v.u),2):v.u<.92?1:4;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.91):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:busker_bell",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/busker_bell"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.073
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 1
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": 1.6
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
                    "0.5625*v.size",
                    "0.5625*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 18,
                    "texture_height": 90,
                    "uv": [
                        "v.flip<0?18:0",
                        "18*v.frame"
                    ],
                    "uv_size": [
                        "18*v.flip",
                        18
                    ]
                }
            }
        }
    }
}
