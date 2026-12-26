"""질풍 돌진 · 양옆으로 갈라진 바람 자국이 등 뒤에서 어깨를 스치고 전방으로 길게 빠져나갑니다."""
from pixels import sprite, strip

TAGS = ['trail', 'glow']
PREVIEW = {'width': 6.69, 'height': 3.85, 'focus_z': 2.18, 'body': True, 'floor': 0, 'every': 1.63}
SECONDS = 3.26
COLORS = {'k': '1a4356', 'a': '23637c', 'b': '248c99', 'c': '45bfba', 'd': '7adac9', 'e': 'a3f6ea', 'f': 'f6fffa'}
TILES = [
    (10, 15, """
.......edefff
..becbddfe..
.....cc.....
"""),
    (4, 14, """
.....................deeff
...............ddefeeeff..
....c..cddeddefeeeedc.....
..b...cccceeeddc..........
.......bc.................
"""),
    (1, 14, """
............................efff
....................deeeffffff..
..........c.cdddeeeffeeddddc....
..b.b....cccdeeeeeddcc..........
......c...dec...................
"""),
    (1, 15, """
............................eff.
....................de...eff...
................d..efeed........
.........c..dee..dd.............
"""),
    (2, 16, """
..........................de.
....................d........
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 34, 34)


UPDATE = (
    "v.birth=1.49-v.particle_lifetime;"
    "v.id=Math.clamp(Math.floor(v.birth*30-0.001),0,19);"
    "v.j=Math.floor(v.id/2);"
    "v.side=1-2*Math.mod(v.id,2);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.time=v.t-(.155+.135*v.i);"
    "v.d=.53;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.hand*(.79+.12*Math.mod(v.i*3,4)+.45*v.u);"
    "v.y=1.34-.21*Math.mod(3*v.i,5)+.095*v.s;"
    "v.z=-.16+4.58*v.u;"
    "v.turn=0;"
    "v.frame=v.u<.13?0:(v.u<.34?1:(v.u<.66?2:(v.u<.83?3:4)));"
    "v.flip=v.side;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.14):0;"
    "v.axis=v.h-90+90+v.hand*8;"
    "v.pitch=-v.hand*(24+v.i*5);"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:slipstream_dash",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/slipstream_dash"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.67667
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 40
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.49-v.emitter_age"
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
                    "1.0625*v.size",
                    "1.0625*v.size"
                ],
                "facing_camera_mode": "direction_z",
                "uv": {
                    "texture_width": 34,
                    "texture_height": 170,
                    "uv": [
                        "v.flip<0?34:0",
                        "34*v.frame"
                    ],
                    "uv_size": [
                        "34*v.flip",
                        34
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
