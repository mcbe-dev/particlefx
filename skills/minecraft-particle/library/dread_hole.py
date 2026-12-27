"""가슴에 난 구멍 · 가슴 한가운데에 먹빛 점이 파이고 가장자리가 찢어진 구멍으로 커집니다. 색이 빠진 파편이 안으로 빨려 들어갑니다."""
from pixels import sprite, strip

TAGS = ['magic', 'orbit']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.98}
SECONDS = 3.96
COLORS = {'k': '241f36', 'a': '45425e', 'b': '686686', 'c': '8c9bb3', 'd': 'b8c5ce'}
TILES = [
    (3, 3, """
.aa.
akkb
.ba.
"""),
    (2, 3, """
.aba.
bkkka
akkka
.kka.
"""),
    (1, 1, """
..aaab..
.akkkkb.
akkkkkba
bkkkkkkb
akkkkka.
.bkkkaa.
.b.aa...
"""),
    (1, 1, """
..baba..
.bkkkka.
bkkkkkka
akkkkkkb
akkkkkka
.kkkkkb.
.bakka..
..b..a..
"""),
    (1, 3, """
b..a..a
..k..b.
b....k.
"""),
    (3, 3, """
..c
dba
.a.
"""),
    (3, 4, """
b.aa
..k.
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=1.84-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,6);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.time=v.t-(v.j==0?.061:.308+.107*v.j);"
    "v.d=v.j==0?1.509:.593;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.x=v.j==0?0:.613*(1-v.u*v.u)*Math.cos(v.a+84*v.e);"
    "v.y=v.j==0?1.128:1.128+.517*(1-v.u*v.u)*Math.sin(v.a+84*v.e);"
    "v.z=.229+.009*v.j;"
    "v.turn=v.j==0?21*v.u:v.a+166*v.u;"
    "v.frame=v.j==0?(v.u<.14?0:v.u<.28?1:v.u<.44?2:v.u<.83?3:4):v.u<.73?5:6;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(v.j==0?.948:.682):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:dread_hole",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/dread_hole"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.373
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 21
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.84-v.emitter_age"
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
