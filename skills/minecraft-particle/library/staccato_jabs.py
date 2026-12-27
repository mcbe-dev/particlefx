"""스타카토 · 작은 검은 음표마다 아래쪽에 점 하나가 찍힙니다. 음표들이 공중에서 통통 끊어 뛰고 점만 한 박자 더 남습니다."""
from pixels import sprite, strip

TAGS = ['trail']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.049}
SECONDS = 4.098
COLORS = {'a': '45425e', 'b': '686686', 'e': 'e5f3f0', 'g': 'ffd878'}
TILES = [
    (3, 4, """
.bb.
.ba.
"""),
    (2, 2, """
..eea
..b..
..a..
bba..
aa...
"""),
    (2, 1, """
..eea
..b..
..a..
bba..
aa...
.....
.gg..
"""),
    (2, 1, """
..eea
..b..
..a..
bba..
aa...
.....
.....
.gg..
"""),
    (4, 4, """
gg
gg
"""),
    (3, 4, """
b.g
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=1.909-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,3);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(.067+.274*v.j);"
    "v.d=0.797;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.x=-.218-.268*v.j;"
    "v.y=1.364+.391*Math.abs(Math.sin(367*v.u))*(1-v.u)+.159*v.j;"
    "v.z=0.294;"
    "v.turn=-6+16*v.s;"
    "v.frame=v.u<.1?0:v.u<.27?1:v.u<.43?2:v.u<.73?3:v.u<.88?4:5;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.843):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:staccato_jabs",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/staccato_jabs"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.223
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 12
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.909-v.emitter_age"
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
                    "texture_height": 60,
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
