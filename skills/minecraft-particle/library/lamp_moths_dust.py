"""빛에 드러난 부유먼지 · 어두운 통로에 빛이 비치면 먼지 알갱이가 좁은 사선 안에서만 반짝입니다. 빛이 지나간 자리부터 꺼집니다."""
from pixels import sprite, strip

TAGS = ['glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 3.57}
SECONDS = 7.14
COLORS = {'k': '2a1d24', 'a': '543322', 'b': '835428', 'c': 'b7833e', 'd': 'e1b54d', 'e': 'f8dd86', 'f': 'fffad2'}
TILES = [
    (1, 2, """
.b.
.a.
"""),
    (1, 2, """
.ec
db.
"""),
    (1, 1, """
.f.
ded
.e.
"""),
    (1, 2, """
.c.
..d
"""),
    (1, 2, """
.b.
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 6, 6)


UPDATE = (
    "v.birth=3.45-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,16);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.134+.084*v.j);"
    "v.d=1.54+.21*v.r;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=-.84+.098*v.j+.16*Math.sin(390*v.u+v.a);"
    "v.y=.31+1.87*v.q-.23*v.u+.1*Math.sin(390*v.u+v.a);"
    "v.z=.67*(v.r-.5);"
    "v.turn=v.a+57*v.u;"
    "v.frame=v.u<.21?0:(v.u<.39?1:(v.u<.76?(Math.cos(1210*v.u+v.a)>.63?2:1):(v.u<.9?3:4)));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.48+.24*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:lamp_moths_dust",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/lamp_moths_dust"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.873
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 51
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "3.45-v.emitter_age"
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
                    "0.1875*v.size",
                    "0.1875*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 6,
                    "texture_height": 30,
                    "uv": [
                        "v.flip<0?6:0",
                        "6*v.frame"
                    ],
                    "uv_size": [
                        "6*v.flip",
                        6
                    ]
                }
            }
        }
    }
}
