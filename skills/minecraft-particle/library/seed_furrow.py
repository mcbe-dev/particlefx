"""줄뿌림 · 손에서 날아간 씨앗이 고랑을 따라 앞쪽부터 하나씩 땅에 박히고 흙이 살짝 덮입니다."""
from pixels import sprite, strip

TAGS = ['trail']
PREVIEW = {'width': 5.21, 'height': 3.85, 'focus_z': 1.44, 'body': True, 'floor': 0, 'every': 2.68}
SECONDS = 5.36
COLORS = {'k': '2a1d24', 'a': '543322', 'b': '835428', 'c': 'b7833e', 'd': 'e1b54d', 'e': 'f8dd86', 'f': 'fffad2'}
TILES = [
    (2, 3, """
.ed.
.ba.
"""),
    (2, 3, """
.de
cba
"""),
    (2, 3, """
.ec.
bbaa
"""),
    (1, 3, """
cbcba
aaaaa
"""),
    (1, 3, """
.a..b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.56-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,7);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.1+.119*v.j);"
    "v.d=1.29+.13*v.r;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.flight=Math.min(1,v.u/.51);"
    "v.x=.38*(1-v.flight)+.044*v.hand*v.flight;"
    "v.y=.051+.82*(1-v.flight)+.41*Math.sin(180*v.flight);"
    "v.z=.25+(.45+.31*v.j)*v.flight;"
    "v.turn=v.hand*201*Math.sin(180*v.flight);"
    "v.frame=(v.u<0.16?0:(v.u<0.51?1:(v.u<0.61?2:(v.u<0.87?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.85):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:seed_furrow",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/seed_furrow"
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
                "max_lifetime": "2.56-v.emitter_age"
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
                "facing_camera_mode": "lookat_xyz",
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
                }
            },
            "minecraft:particle_appearance_lighting": {}
        }
    }
}
