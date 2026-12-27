"""오색 주파수 · 공연자 뒤편에 다섯 빛깔의 가느다란 음파가 양옆으로 출렁입니다. 마지막 박자가 닿은 양끝에서 덩달아 크게 튑니다."""
from pixels import sprite, strip

TAGS = ['trail', 'glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.319}
SECONDS = 4.638
COLORS = {'b': '814ea2', 'c': 'b068d5', 'd': 'df99f0', 'e': 'ffcdee', 'g': 'fc829d', 'x': 'ffb268', 'y': '43dcbc', 'z': '409efb'}
TILES = [
    (2, 4, """
eddcc
"""),
    (1, 3, """
..ggg...
.gg.gg..
gg...ggg
"""),
    (1, 3, """
..xxx...
.xx.xx..
xx...xxx
"""),
    (1, 3, """
..yyy...
.yy.yy..
yy...yyy
"""),
    (1, 3, """
..zzz...
.zz.zz..
zz...zzz
"""),
    (1, 3, """
..ddd...
.dd.dd..
dd...ddd
"""),
    (2, 4, """
d..d..
..c..b
"""),
    (2, 4, """
d...b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.179-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,9);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.time=v.t-(.111+.132*v.i);"
    "v.d=1.324;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.hand*(.223+.283*v.i);"
    "v.y=1.293+.318*Math.sin(v.t*591-57*v.i)+.271*v.s*(v.i==4?1:0);"
    "v.z=-0.238;"
    "v.turn=v.hand*43*Math.cos(591*v.t-57*v.i);"
    "v.frame=v.u<.11?0:v.u<.76?1+Math.mod(v.i,5):v.u<.93?6:7;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.916):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:wave_curtain",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/wave_curtain"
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
                "max_lifetime": "2.179-v.emitter_age"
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
                    "texture_height": 80,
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
