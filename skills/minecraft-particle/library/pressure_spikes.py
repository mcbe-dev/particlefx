"""심해 수압 · 양쪽 어깨 바깥쪽의 공기방울이 안쪽으로 찌그러집니다. 아래쪽부터 잇달아 터지며 좁은 물살이 위로 샙니다."""
from pixels import sprite, strip

TAGS = ['glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.43}
SECONDS = 4.86
COLORS = {'k': '172f58', 'a': '216298', 'b': '308ec2', 'c': '51c1df', 'd': '8ae4f0', 'e': 'bff8fa', 'f': 'f3ffff'}
TILES = [
    (1, 2, """
.eed.
d...c
c...b
.bbc.
"""),
    (2, 2, """
.ee.
d..c
c..b
.cb.
"""),
    (2, 2, """
.ed.
.dc.
.bc.
"""),
    (2, 2, """
.f.
.d.
.c.
.b.
"""),
    (1, 3, """
e..d.
.b...
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.31-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,5);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.a=137.51*v.j;"
    "v.time=v.t-(.107+.193*v.i);"
    "v.d=1.47;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.pulse=Math.min(1,v.u/.54);"
    "v.release=Math.clamp((v.u-.47)/.53,0,1);"
    "v.x=v.hand*(.763-.31*v.pulse);"
    "v.y=.584+.31*v.i+.42*v.release;"
    "v.z=.1*Math.sin(v.a)+.16*v.release;"
    "v.turn=0;"
    "v.frame=(v.u<0.24?0:(v.u<0.41?1:(v.u<0.53?2:(v.u<0.69?3:4))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.94):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:pressure_spikes",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/pressure_spikes"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.323
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 18
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.31-v.emitter_age"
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
