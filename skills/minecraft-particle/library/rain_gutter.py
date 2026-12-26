"""처마 낙수 · 일정한 간격으로 처마를 따라 빗줄기가 흘러내려 지면에 작은 물보라를 세웁니다."""
from pixels import sprite, strip

TAGS = ['drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.93}
SECONDS = 5.86
COLORS = {'k': '172f58', 'a': '216298', 'b': '308ec2', 'c': '51c1df', 'd': '8ae4f0', 'e': 'bff8fa', 'f': 'f3ffff'}
TILES = [
    (2, 3, """
.dc
..b
"""),
    (2, 2, """
.d.
.e.
.d.
.c.
"""),
    (2, 1, """
.f.
.e.
.b.
...
.d.
.c.
"""),
    (1, 2, """
d..f.c
.deed.
.abb..
"""),
    (1, 3, """
e...d.
..c...
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.81-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,19);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.08+.077*v.j);"
    "v.d=.84+.18*v.r;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.drop=Math.min(1,v.u/.69);"
    "v.x=-.84+.42*Math.mod(v.j,5);"
    "v.y=.092+1.93*(1-v.drop*v.drop);"
    "v.z=.16*Math.sin(v.a);"
    "v.turn=0;"
    "v.frame=(v.u<0.1?0:(v.u<0.26?1:(v.u<0.69?2:(v.u<0.85?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.68+.23*v.r):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:rain_gutter",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/rain_gutter"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 1.023
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 60
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.81-v.emitter_age"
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
            },
            "minecraft:particle_appearance_lighting": {}
        }
    }
}
