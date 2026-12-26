"""산성 빗방울 · 연두색 빗방울이 땅에 닿으면 바닥에 누런 얼룩을 남기고 그 자리에서 짧은 연기가 피어오릅니다."""
from pixels import sprite, strip

TAGS = ['cloud']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.91}
SECONDS = 5.82
COLORS = {'k': '1b3026', 'a': '355223', 'b': '588326', 'c': '83ad31', 'd': 'abcf40', 'e': 'd8ed6c', 'f': 'f9ffa6', 'g': 'b49530', 'x': 'e5c962'}
TILES = [
    (4, 4, """
.d
eb
"""),
    (3, 3, """
.e.
.d.
.c.
"""),
    (2, 4, """
.eg.
gxgga
"""),
    (3, 3, """
.xe.
egxc
.gaa
"""),
    (1, 3, """
..d..g.
.c..b..
gaa..a
"""),
    (2, 4, """
d..g.
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.79-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,13);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.09+.086*v.j);"
    "v.d=1.18+.19*v.r;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.fall=Math.min(1,v.u/.44);"
    "v.steam=Math.clamp((v.u-.58)/.42,0,1);"
    "v.x=1.16*Math.cos(v.a)+.21*v.fall;"
    "v.y=.083+(1.74+.51*v.q)*(1-v.fall*v.fall)+.34*v.steam;"
    "v.z=.93*Math.sin(v.a);"
    "v.turn=0;"
    "v.frame=(v.u<0.12?0:(v.u<0.44?1:(v.u<0.55?2:(v.u<0.68?3:(v.u<0.87?4:5)))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.71+.22*v.r):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:toxic_rain",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/toxic_rain"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.723
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 42
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.79-v.emitter_age"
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
            },
            "minecraft:particle_appearance_lighting": {}
        }
    }
}
