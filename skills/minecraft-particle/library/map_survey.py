"""미지의 지역 발견 · 탐험가 발밑에서 호출하면 지도 양쪽이 펼쳐지고 점선 끝에 붉은 목적지가 찍힙니다."""
from pixels import sprite, strip

TAGS = ['icon']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.74}
SECONDS = 3.48
COLORS = {'a': '67422c', 'b': '9e6c42', 'c': 'c8985a', 'd': 'edc886', 'e': 'fff2c0', 'f': 'fffff8', 'g': 'd22634'}
TILES = [
    (1, 3, """
................
................
.......dd.......
.......eeee.....
.......ddfc.....
.......cedc.....
.......eddb.....
.......eddb.....
.......edcb.....
.......dcc......
................
................
"""),
    (1, 3, """
................
....b.......a...
....dcddd..ef...
....dbfeeeedd...
....dbeddfcdd...
....dcdcedcde...
....cbdeddbee...
....cbdeddbed...
....caeedcbee...
....a.ddcc.dd...
................
................
"""),
    (1, 3, """
................
...bb.......ac..
..efdcddd..efeb.
.efedbfeeeedddb.
.edddbeddfcddcb.
.dfedcdcedcdeca.
.dedcbdeddbeeeb.
.dedcbdeddbedca.
.edccaeedcbeeca.
.dcba.ddcc.ddca.
................
................
"""),
    (1, 3, """
................
...bb.......ac..
..efdcddd..efeb.
.efeabfeeeedddb.
.edadbeddfcddcb.
.dfeacdcedcdeca.
.dedcaaaddbeeeb.
.dedgbdeddbedca.
.edccaeedcbeeca.
.dcba.ddcc.ddca.
................
................
"""),
    (1, 3, """
................
...bb.......ac..
..efdcddd..efeb.
.efeabfegeegddb.
.edadbeddggddcb.
.dfeacdceggdeca.
.dedcaaagdbgeeb.
.dedgbdeddbedca.
.edccaeedcbeeca.
.dcba.ddcc.ddca.
................
................
"""),
    (1, 3, """
.............f..
...bb.......fef.
..efdcddd..effb.
.efeabfegeegddb.
.edadbeddggddcb.
.dfeacdceggdeca.
.dedcaaagdbgeeb.
.dedgbdeddbedca.
.edccaeedcbeeca.
.dcba.ddcc.ddca.
................
................
"""),
    (1, 3, """
................
...bb.......ac..
..efdcddd..efeb.
.efeabfegeegddb.
.edadbeddggddcb.
.dfeacdceggdeca.
.dedcaaagdbgeeb.
.dedgbdeddbedca.
.edccaeedcbeeca.
.dcba.ddcc.ddca.
................
................
"""),
    (1, 3, """
................
................
......ddd.......
......feee......
......eddf......
......dced......
......dedd......
......dedd......
......eedc......
......ddcc......
................
................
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
    "v.turn=0;"
    "v.frame=(v.u<0.07?0:(v.u<0.14?1:(v.u<0.27?2:(v.u<0.43?3:(v.u<0.51?4:(v.u<0.64?5:(v.u<0.91?6:7)))))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.9):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:map_survey",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/map_survey"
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
                    "texture_height": 144,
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
