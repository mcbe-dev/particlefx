"""모래에 묻힌 발자국 · 깊게 파인 발자국 위로 모래가 비스듬히 흘러들어 오래된 자국부터 메워집니다."""
from pixels import sprite, strip

TAGS = ['trail']
PREVIEW = {'width': 4.41, 'height': 3.85, 'focus_z': 1.06, 'body': True, 'floor': 0, 'every': 2.98}
SECONDS = 5.96
COLORS = {'k': '2a1d24', 'a': '543322', 'b': '835428', 'c': 'b7833e', 'd': 'e1b54d', 'e': 'f8dd86', 'f': 'fffad2'}
TILES = [
    (1, 2, """
.cbb.
abaa.
.aa..
"""),
    (1, 1, """
.eddd.
dbaab.
cakab.
.aka..
.cab..
.baaa.
"""),
    (1, 1, """
.eddd.
ccbaa.
dckab.
.aca..
.cab..
.baba.
"""),
    (1, 1, """
.dddb.
.dcda.
.ccca.
..cc..
..bbb.
..caa.
"""),
    (1, 2, """
.bb..
..a..
...b.
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.86-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,4);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.107+.201*v.j);"
    "v.d=1.63+.087*v.r;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=.17*v.hand;"
    "v.y=.023;"
    "v.z=.38+.461*v.j;"
    "v.turn=90-v.h-9*v.hand;"
    "v.frame=(v.u<0.08?0:(v.u<0.35?1:(v.u<0.51?2:(v.u<0.76?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.11):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:sunken_tracks",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/sunken_tracks"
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
                "max_lifetime": "2.86-v.emitter_age"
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
                "facing_camera_mode": "direction_z",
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
