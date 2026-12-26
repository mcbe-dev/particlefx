"""사냥감 흔적 · 대상 어깨에서 보랏빛 연기가 한쪽으로 얇게 새어 나오며 짧은 간격을 두고 두 번 짙어집니다."""
# Spawn at the receiving entity’s feet. Supply its facing as variable.yaw.
from pixels import sprite, strip

TAGS = ['cloud', 'drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.49}
SECONDS = 4.98
COLORS = {'k': '291831', 'a': '482650', 'b': '70408c', 'c': 'a85fd3', 'd': 'e985ed', 'e': 'fbc5ff', 'f': 'fffff4'}
TILES = [
    (2, 2, """
.cd.
dcb
ba.
"""),
    (1, 2, """
..ed.
dcdbc
caab.
"""),
    (1, 2, """
..edc.
ec..ba
b...ba
.abb..
"""),
    (1, 3, """
.d..a.
b..a..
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
    "v.birth=2.35-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,9);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.sa=Math.sin(v.a);"
    "v.time=v.t-(.12+.099*v.j+.23*Math.floor(v.j/5));"
    "v.d=0.84;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.x=.34+.43*v.e+.09*Math.sin(380*v.u+v.a);"
    "v.y=1.26+.18*v.sa+.42*v.u*v.u;"
    "v.z=.22-.48*v.u;"
    "v.turn=v.sa*73*v.u;"
    "v.frame=(v.u<0.16?0:(v.u<0.37?1:(v.u<0.66?2:(v.u<0.84?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.66+.28*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:hunted_smoke",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/hunted_smoke"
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
                "max_lifetime": "2.35-v.emitter_age"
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
