"""독안개 정화 · 대상 주위의 보라색 독안개가 한 줄기씩 위로 뽑히며 하얗게 바뀐 뒤 바람에 풀립니다."""
# Spawn at the receiving entity’s feet. Supply its facing as variable.yaw.
from pixels import sprite, strip

TAGS = ['cloud', 'drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.38}
SECONDS = 4.76
COLORS = {'k': '291831', 'a': '482650', 'b': '70408c', 'c': 'a85fd3', 'd': 'e985ed', 'e': 'fbc5ff', 'f': 'fffff4', 'g': '78d6b7', 'x': 'b2efdf', 'y': 'f5ffef'}
TILES = [
    (1, 2, """
.dcc.
cbba.
baa.
"""),
    (1, 2, """
..edc.
ecbbab
bbaaa.
"""),
    (1, 2, """
.ggxc.
gxgbc
.cca.
"""),
    (1, 2, """
.yxxg.
xg..gg
..bg..
"""),
    (1, 3, """
.x..g.
...g.
"""),
    (3, 3, """
.g
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.24-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,11);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.ca=Math.cos(v.a);"
    "v.sa=Math.sin(v.a);"
    "v.time=v.t-(.11+.076*v.j);"
    "v.d=1.01;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=.46*v.sa+.33*v.u*v.u;"
    "v.y= .46+.81*v.q+.88*v.u;"
    "v.z=.39*v.ca;"
    "v.turn=v.ca*(17+89*v.u);"
    "v.frame=(v.u<0.13?0:(v.u<0.34?1:(v.u<0.51?2:(v.u<0.7?3:(v.u<0.89?4:5)))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.86+.22*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:belladonna_cure",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/belladonna_cure"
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
                "max_lifetime": "2.24-v.emitter_age"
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
