"""채굴 불가 · 희끗한 타격 자국이 네 방향으로 갈라집니다. 붉은 금속 결이 갈라진 자리를 다시 잡아당겨 단단하게 맞물립니다."""
from pixels import sprite, strip

TAGS = ['glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.1}
SECONDS = 4.2
COLORS = {'k': '22222f', 'a': '3c4055', 'b': '595d75', 'c': '7c8298', 'd': 'a4acc0', 'e': 'c8d2e1', 'f': 'f3f8fe', 'g': 'b12146', 'x': 'fa6a53', 'y': 'ffdb81'}
TILES = [
    (2, 2, """
e...
dec.
.cde
"""),
    (1, 2, """
.cd...
..eec.
...ccf
"""),
    (1, 2, """
.xy..g
.gxggx
g..gb.
"""),
    (1, 3, """
.xggb
cbbaa
"""),
    (1, 3, """
.c..b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.98-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,7);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.i=Math.floor(v.j/2);"
    "v.time=v.t-(.102+.081*v.j);"
    "v.d=1.61-.071*v.j;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.arc=4*v.u*(1-v.u);"
    "v.ang=90*v.i+45;"
    "v.rad=.089+.43*v.arc+.16*Math.mod(v.j,2);"
    "v.x=Math.cos(v.ang)*v.rad;"
    "v.y=.712+Math.sin(v.ang)*v.rad;"
    "v.z=0;"
    "v.turn=v.ang-135;"
    "v.frame=(v.u<0.14?0:(v.u<0.4?1:(v.u<0.63?2:(v.u<0.9?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.16):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:ore_refusal",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/ore_refusal"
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
                "max_lifetime": "1.98-v.emitter_age"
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
            }
        }
    }
}
