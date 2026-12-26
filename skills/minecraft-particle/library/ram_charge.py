"""산양 돌진 · 두 뿔 모양의 잔상이 어깨 옆에서 튀어나와 앞을 향해 좁혀들고 끝이 먼저 부서집니다."""
from pixels import sprite, strip

TAGS = ['trail', 'creature']
PREVIEW = {'width': 5.55, 'height': 3.85, 'focus_z': 1.63, 'body': True, 'floor': 0, 'every': 1.56}
SECONDS = 3.12
COLORS = {'k': '352437', 'a': '6e4942', 'b': '976a4f', 'c': 'bc956e', 'd': 'dfbb84', 'e': 'f3dbb4', 'f': 'fff5ea'}
TILES = [
    (1, 2, """
.............
............
............
............
............
............
............
............
.cba........
..dba.......
...ba.......
"""),
    (1, 2, """
.............
............
............
............
.dba..ddd.bb
dcb..eabbb.b
dca...aaab.a
.ca......b..
.cba........
..dba.......
...ba.......
"""),
    (1, 2, """
.....efee....
...eedcdee..
..edbaaaade.
.edba...abdc
.dba..ddd.bb
dcb..eabbb.b
dca...aaab.a
.ca......b..
.cba........
..dba.......
...ba.......
"""),
    (1, 2, """
.............
............
..edbaaaade.
.edba...abdc
.dba..ddd.bb
dcb..eabbb.b
dca...aaab.a
.ca......b..
.cba........
..dba.......
...ba.......
"""),
    (1, 2, """
.............
............
............
............
............
............
dca...aaab.a
.ca......b..
.cba........
..dba.......
...ba.......
"""),
    (1, 2, """
.............
............
............
............
............
............
............
............
............
..dba.......
...ba.......
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 16, 16)


UPDATE = (
    "v.birth=1.42-v.particle_lifetime;"
    "v.id=Math.clamp(Math.floor(v.birth*20-0.001),0,3);"
    "v.j=Math.floor(v.id/2);"
    "v.side=1-2*Math.mod(v.id,2);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.time=v.t-(.22);"
    "v.d=0.84;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.hand*(.57+.23*v.s-.27*v.u);"
    "v.y=1.04+.25*v.s;"
    "v.z=.57+2.75*v.u*v.u;"
    "v.turn=-26*v.hand*v.s;"
    "v.frame=(v.u<0.11?0:(v.u<0.23?1:(v.u<0.68?2:(v.u<0.81?3:(v.u<0.92?4:5)))));"
    "v.flip=(v.hand)*v.side;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.16):0;"
    "v.axis=v.h-90+(v.hand*38);"
    "v.pitch=-12;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:ram_charge",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/ram_charge"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.21
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 12
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.42-v.emitter_age"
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
                "rotation": "v.turn*v.side"
            },
            "minecraft:particle_appearance_billboard": {
                "size": [
                    "0.5*v.size",
                    "0.5*v.size"
                ],
                "facing_camera_mode": "direction_z",
                "uv": {
                    "texture_width": 16,
                    "texture_height": 96,
                    "uv": [
                        "v.flip<0?16:0",
                        "16*v.frame"
                    ],
                    "uv_size": [
                        "16*v.flip",
                        16
                    ]
                },
                "direction": {
                    "mode": "custom",
                    "custom_direction": [
                        "-v.side*Math.sin(v.axis)*Math.cos(v.pitch)",
                        "v.side*Math.sin(v.pitch)",
                        "v.side*Math.cos(v.axis)*Math.cos(v.pitch)"
                    ]
                }
            }
        }
    }
}
