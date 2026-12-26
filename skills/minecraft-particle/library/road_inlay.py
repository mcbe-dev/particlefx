"""돌길 유도등 · 돌길 틈에 묻힌 황동 쐐기들이 전방을 향해 잇달아 켜지고 안쪽 빛부터 소등됩니다."""
from pixels import sprite, strip

TAGS = ['glow']
PREVIEW = {'width': 5.2, 'height': 3.85, 'focus_z': 1.44, 'body': True, 'floor': 0, 'every': 2.76}
SECONDS = 5.52
COLORS = {'k': '2a1d24', 'a': '543322', 'b': '835428', 'c': 'b7833e', 'd': 'e1b54d', 'e': 'f8dd86', 'f': 'fffad2'}
TILES = [
    (2, 3, """
..bba.
.baab.
.aa...
"""),
    (1, 3, """
...de...
..cddc..
.cbaabc.
ab....ba
"""),
    (1, 2, """
...ff...
..feef..
.edccde.
dc....cd
ba....ab
"""),
    (1, 3, """
...ee...
..dcbd..
.ca..bc.
ab....ba
"""),
    (1, 4, """
..c..c.
.a....a
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.64-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,5);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(.11+.203*v.j);"
    "v.d=1.34;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=0;"
    "v.y=0.022;"
    "v.z=.54+.49*v.j;"
    "v.turn=90-v.h;"
    "v.frame=(v.u<0.12?0:(v.u<0.24?1:(v.u<0.51?2:(v.u<0.82?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.16):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:road_inlay",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/road_inlay"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.323
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 18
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
                    "0.3125*v.size",
                    "0.3125*v.size"
                ],
                "facing_camera_mode": "direction_z",
                "uv": {
                    "texture_width": 10,
                    "texture_height": 50,
                    "uv": [
                        "v.flip<0?10:0",
                        "10*v.frame"
                    ],
                    "uv_size": [
                        "10*v.flip",
                        10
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
            }
        }
    }
}
