"""모래톱 붕괴 · 긴 모래톱 가운데로 바닷물이 파고들어 양쪽 모래가 밀려나며 통로가 끊어집니다."""
from pixels import sprite, strip

TAGS = ['structure']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.73}
SECONDS = 5.46
COLORS = {'k': '2a1d24', 'a': '543322', 'b': '835428', 'c': 'b7833e', 'd': 'e1b54d', 'e': 'f8dd86', 'f': 'fffad2', 'g': '327997', 'x': '7fddeb', 'y': 'fbf6e8'}
TILES = [
    (2, 3, """
.cdbb.
ccddcb
bbbaaa
"""),
    (1, 3, """
.dedcca
ddccddc
cbcbbba
.baaba.
"""),
    (1, 3, """
.cddcca
ccggxdc
bgxxgga
.bagga.
"""),
    (1, 3, """
.gyxxdb
ggxgbaa
.xggg..
"""),
    (2, 4, """
g..x..
...x.b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.61-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,9);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.1+.126*v.i);"
    "v.d=1.59+.08*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.wash=Math.clamp((v.u-.38)/.53,0,1);"
    "v.x=v.hand*(.196+.41*v.wash);"
    "v.y=.021+.001*v.j;"
    "v.z=-.79+.396*v.i;"
    "v.turn=90-v.h-13*v.hand*v.wash;"
    "v.frame=(v.u<0.09?0:(v.u<0.34?1:(v.u<0.5?2:(v.u<0.77?3:4))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.48):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:sandbar_breach",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/sandbar_breach"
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
                "max_lifetime": "2.61-v.emitter_age"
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
            },
            "minecraft:particle_appearance_lighting": {}
        }
    }
}
