"""작은 악마 날개 · 등 뒤에서 검은 날개가 접힌 채 솟아납니다. 붉은 막이 팽팽하게 펼쳐지며 뾰족한 날개 끝이 한 번 내려찍습니다."""
from pixels import sprite, strip

TAGS = ['magic', 'creature']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.014}
SECONDS = 4.028
COLORS = {'k': '231e34', 'a': '4d3069', 'b': '814ea2', 'g': 'b63457', 'x': 'f6695e'}
TILES = [
    (4, 5, """
..aa.
.abbk
abkk.
kk...
"""),
    (3, 4, """
..aak..
.abbkk.
abggbbk
akgkkaa
k..k...
"""),
    (2, 4, """
...aaak...
..abgbak..
.abgggbak.
abxgkggbak
akga.kkaba
k.k....k.a
"""),
    (1, 3, """
.....aaak...
...aabggak..
..abggggbak.
.abxgggggbak
axggkagkggbk
akga.k..kkak
k..k.......a
"""),
    (2, 4, """
..aaa....
.abggak..
abgxgbak.
agggggbak
gkkakgkak
k..k..k..
"""),
    (3, 5, """
.a...b.
k.g..a.
..k....
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 14, 14)


UPDATE = (
    "v.birth=1.874-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,1);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.time=v.t-(0.116);"
    "v.d=1.563;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.hand*(.337+.327*v.s);"
    "v.y=1.196+.231*v.s;"
    "v.z=-0.172;"
    "v.turn=v.hand*(53*Math.cos(413*v.u)-11);"
    "v.frame=(v.u<0.11?0:(v.u<0.26?1:(v.u<0.41?2:(v.u<0.66?3:(v.u<0.83?4:5)))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.043):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:night_wing",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/night_wing"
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
                "max_lifetime": "1.874-v.emitter_age"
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
                    "0.4375*v.size",
                    "0.4375*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 14,
                    "texture_height": 84,
                    "uv": [
                        "v.flip<0?14:0",
                        "14*v.frame"
                    ],
                    "uv_size": [
                        "14*v.flip",
                        14
                    ]
                }
            }
        }
    }
}
