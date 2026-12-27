"""나쁜 꿈 깨우기 · 귀 뒤에서 어두운 조각들이 끌려 나와 작은 박쥐가 되고 날이 밝듯 빛을 받으면 사라집니다."""
from pixels import sprite, strip

TAGS = ['creature', 'magic']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2}
SECONDS = 4
COLORS = {'k': '231e34', 'a': '4d3069', 'b': '814ea2', 'f': 'fff9f8', 'g': 'fde776'}
TILES = [
    (4, 4, """
ba
kk
"""),
    (3, 3, """
b..b
.ak.
.kk.
"""),
    (1, 3, """
b.....b
.bkakb.
..aka..
"""),
    (1, 3, """
bba.aab
.akaka.
...k...
"""),
    (1, 3, """
.b...b.
..gag..
..aka..
"""),
    (3, 3, """
.g.
gfg
.g.
"""),
    (3, 4, """
g.b
"""),
    (4, 4, """
b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=1.86-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,3);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.a=137.51*v.j;"
    "v.time=v.t-(.13+.184*v.j);"
    "v.d=0.957;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.hand*(.258+.549*v.e);"
    "v.y=1.639+.392*v.u+.096*Math.sin(715*v.u+v.a);"
    "v.z=-.127+.181*v.i;"
    "v.turn=v.hand*18*v.s;"
    "v.frame=v.u<.14?0:v.u<.28?1:v.u<.64?2+Math.mod(Math.floor(v.u*16),2):v.u<.72?4:v.u<.82?5:v.u<.94?6:7;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.86-.117*v.i):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:purge_dream",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/purge_dream"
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
                "max_lifetime": "1.86-v.emitter_age"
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
