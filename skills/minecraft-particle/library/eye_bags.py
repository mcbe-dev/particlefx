"""짙어지는 다크서클 · 눈 아래 가늘고 푸르스름한 그늘이 점차 두꺼워집니다. 살짝 감긴 눈꺼풀이 억지로 열리는 순간 그늘 두 겹이 볼 쪽까지 축 처집니다."""
from pixels import sprite, strip

TAGS = ['drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.37}
SECONDS = 4.74
COLORS = {'k': '241f36', 'a': '45425e', 'b': '686686', 'c': '8c9bb3', 'd': 'b8c5ce', 'e': 'e5f3f0', 'f': 'fffdf0', 'g': '82659e', 'x': '554574'}
TILES = [
    (3, 4, """
bccc
.bb.
"""),
    (2, 3, """
.kkkaa
ededdb
.gbxg.
"""),
    (2, 3, """
..aaaa
kkkeek
gbbbxa
.gxxg.
"""),
    (2, 2, """
akaaaa
keekek
gxxxba
.bbxag
..ggg.
"""),
    (1, 2, """
.aaaab.
kkeefek
ggbabbb
.gxxxbb
..gggg.
"""),
    (2, 3, """
bbaaaa
.gxxxg
..ggg.
"""),
    (2, 4, """
b.g..b
.b..g.
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.23-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,1);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.time=v.t-(0.128);"
    "v.d=1.942;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.k=Math.clamp((v.u-.452)*2.225,0,1);"
    "v.x=v.hand*.133;"
    "v.y=1.604-.065*v.k;"
    "v.z=0.276;"
    "v.turn=v.hand*(4+7*v.k);"
    "v.frame=(v.u<0.097?0:(v.u<0.253?1:(v.u<0.457?2:(v.u<0.611?3:(v.u<0.824?4:(v.u<0.92?5:6))))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.682):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:eye_bags",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/eye_bags"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.123
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 6
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.23-v.emitter_age"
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
                    "texture_height": 70,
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
