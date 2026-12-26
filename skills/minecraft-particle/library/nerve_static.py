"""감전 경련 · 어깨와 무릎을 번갈아 타고 내려가는 짧은 전류가 두 차례 튑니다."""
from pixels import sprite, strip

TAGS = ['burst', 'glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.8}
SECONDS = 3.6
COLORS = {'k': '302575', 'a': '51419b', 'b': '8271d6', 'c': 'b7a1ff', 'd': 'f2c24d', 'e': 'ffe797', 'f': 'fffff0'}
TILES = [
    (6, 5, """
...e
..ef
.ed
ee
..d
"""),
    (3, 1, """
......bfe
.....bfe
....cfe
...cfe
..cfeee
..bddef
.....ef
....ef
..edf
.deef
..df
..ee
.de
e
"""),
    (5, 1, """
.de
..fe
...fe
....fe
..eeef
.cfeb
.fe
fe
.ef
..fee
....fe
...ef
..de
..e
"""),
    (5, 3, """
....fe
...ef
.def
.fe
..effe
....ef
...ef
..fe
..e
.e
"""),
    (5, 4, """
...e
..d
.
.
.....e
....d
...d
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 16, 16)


UPDATE = (
    "v.birth=1.66-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,11);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.1+.093*v.j);"
    "v.d=.29+.07*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=v.hand*(.44+.07*Math.sin(360*v.u));"
    "v.y=1.22-.32*Math.mod(v.i,3)+.08*(1-v.u);"
    "v.z=.18+.1*v.q;"
    "v.turn=v.hand*(12-28*v.q);"
    "v.frame=v.u<.12?0:(v.u<.34?1:(v.u<.55?2:(v.u<.77?3:4)));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(.78+.25*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:nerve_static",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/nerve_static"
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
                "max_lifetime": "1.66-v.emitter_age"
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
                    "0.5*v.size",
                    "0.5*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 16,
                    "texture_height": 80,
                    "uv": [
                        "v.flip<0?16:0",
                        "16*v.frame"
                    ],
                    "uv_size": [
                        "16*v.flip",
                        16
                    ]
                }
            }
        }
    }
}
