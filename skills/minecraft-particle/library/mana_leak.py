"""마력 누출 · 어깨와 옆구리에서 새어 나온 푸른 결정이 아래로 처지며 잘게 부서집니다."""
from pixels import sprite, strip

TAGS = ['drift', 'glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.37}
SECONDS = 4.74
COLORS = {'k': '17245c', 'a': '28479e', 'b': '3958d7', 'c': '477ffa', 'd': '49bdf9', 'e': '86f8ff', 'f': 'f5ffff'}
TILES = [
    (2, 2, """
..e.
.fe.
..d.
"""),
    (2, 2, """
..f.
.fed
.edc
..b.
"""),
    (1, 1, """
...e..
..ffc.
.efedb
.edcba
..cba.
..b...
"""),
    (1, 1, """
..e...
.fd..c
.e..ba
..b...
....b.
"""),
    (1, 1, """
.e....
....d.
......
..b...
.....c
"""),
    (1, 3, """
....d
.a...
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.23-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,11);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.12+.112*v.j);"
    "v.d=.59+.17*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.hand*(.32+.64*v.e+.18*v.q);"
    "v.y=1.21-.37*v.q+.18*v.s-.58*v.u*v.u;"
    "v.z=.14+.18*Math.cos(125*v.j)+.07*v.s;"
    "v.turn=v.hand*(45-115*v.u);"
    "v.frame=v.u<.08?0:(v.u<.24?1:(v.u<.49?2:(v.u<.68?3:(v.u<.87?4:5))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.78+.23*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:mana_leak",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/mana_leak"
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
                    "0.25*v.size",
                    "0.25*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 8,
                    "texture_height": 48,
                    "uv": [
                        "v.flip<0?8:0",
                        "8*v.frame"
                    ],
                    "uv_size": [
                        "8*v.flip",
                        8
                    ]
                }
            }
        }
    }
}
