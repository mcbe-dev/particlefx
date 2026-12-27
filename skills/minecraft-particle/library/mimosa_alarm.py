"""발소리에 접히는 미모사 · 발끝 쪽부터 잎이 두 줄씩 안으로 접혀 가느다란 초록 자국을 남긴 뒤 사라집니다."""
from pixels import sprite, strip

TAGS = ['structure']
PREVIEW = {'width': 4.51, 'height': 3.85, 'focus_z': 1.11, 'body': True, 'floor': 0, 'every': 2.76}
SECONDS = 5.52
COLORS = {'k': '1b3026', 'a': '355223', 'b': '588326', 'c': '83ad31', 'd': 'abcf40', 'e': 'd8ed6c', 'f': 'f9ffa6'}
TILES = [
    (2, 3, """
......d.
...dede.
.ddedeb.
ceedcca.
.ccbbba.
"""),
    (2, 4, """
....dd..
.eedcc..
dcccba..
"""),
    (1, 5, """
.cbbccaba.
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 12, 12)


UPDATE = (
    "v.birth=2.64-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,11);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.time=v.t-(.116+.116*v.i);"
    "v.d=2.23-.084*v.i;"
    "v.fold=Math.clamp((v.t-.46-.181*v.i)/.347,0,1);"
    "v.x=v.hand*(.372-.298*v.fold);"
    "v.y=.022+.001*v.j;"
    "v.z=.538+.341*v.i;"
    "v.turn=90-v.h+v.hand*(11+67*v.fold);"
    "v.frame=v.fold<.29?0:(v.fold<.62?1:2);"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?1.33:0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:mimosa_alarm",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/mimosa_alarm"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.623
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 36
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.64-v.emitter_age"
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
                    "0.375*v.size",
                    "0.375*v.size"
                ],
                "facing_camera_mode": "direction_z",
                "uv": {
                    "texture_width": 12,
                    "texture_height": 36,
                    "uv": [
                        "v.flip<0?12:0",
                        "12*v.frame"
                    ],
                    "uv_size": [
                        "12*v.flip",
                        12
                    ]
                },
                "direction": {
                    "mode": "custom",
                    "custom_direction": [
                        0,
                        -1,
                        0
                    ]
                }
            },
            "minecraft:particle_appearance_lighting": {}
        }
    }
}
