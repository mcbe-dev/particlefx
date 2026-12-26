"""낙뢰 직전 정전기 · 팔을 따라 작은 푸른 전류가 위로 타고 오릅니다. 어깨 위에서 두 번 갈라지며 밝게 번쩍입니다."""
from pixels import sprite, strip

TAGS = ['glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.99}
SECONDS = 3.98
COLORS = {'k': '172f58', 'a': '216298', 'b': '308ec2', 'c': '51c1df', 'd': '8ae4f0', 'e': 'bff8fa', 'f': 'f3ffff'}
TILES = [
    (2, 3, """
.c.
.e.
"""),
    (2, 2, """
..f
.ed
.c.
.d.
"""),
    (2, 2, """
.d..
..f.
.fe.
d..e
"""),
    (1, 2, """
...f..
.ee.c.
f..ec.
...d..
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
    "v.birth=1.87-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,7);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.a=137.51*v.j;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.1+.143*v.i);"
    "v.d=1.13;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.rise=Math.clamp((v.u-.03)/.73,0,1);"
    "v.x=v.hand*(.47+.037*Math.sin(1260*v.u+v.a)+.14*v.rise);"
    "v.y=.69+.96*v.rise;"
    "v.z=.14*Math.cos(v.a);"
    "v.turn=0;"
    "v.frame=v.u<.11?0:(v.u<.59?1+Math.mod(Math.floor(14*v.u),2):(v.u<.87?2+Math.mod(Math.floor(19*v.u),2):4));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(.76+.18*v.r):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:ore_static",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/ore_static"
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
                "max_lifetime": "1.87-v.emitter_age"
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
