"""기포 승강류 · 바닥 네 귀퉁이에서 기포가 모여 위로 빨라지는 물기둥이 됩니다. 꼭대기에서는 다시 바깥으로 퍼집니다."""
from pixels import sprite, strip

TAGS = ['glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.77, 'body': False, 'floor': 0, 'every': 2.55}
SECONDS = 5.1
COLORS = {'k': '172f58', 'a': '216298', 'b': '308ec2', 'c': '51c1df', 'd': '8ae4f0', 'e': 'bff8fa', 'f': 'f3ffff'}
TILES = [
    (2, 3, """
.dc.
ec.
"""),
    (2, 2, """
.ef.
d..c
.cb.
"""),
    (2, 2, """
.f.
ece
d.b
.b.
"""),
    (1, 3, """
e..d.
..c..
"""),
    (1, 3, """
d..c.
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.43-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,15);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.11+.073*v.j);"
    "v.d=1.01+.147*v.r;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.az=45+90*v.j+68*v.u;"
    "v.rad=.124+.54*(1-v.u)*(1-v.u)+.65*Math.clamp((v.u-.73)/.27,0,1);"
    "v.x=v.rad*Math.cos(v.az);"
    "v.y=.087+2.22*v.u*v.u;"
    "v.z=1.06+v.rad*Math.sin(v.az);"
    "v.turn=v.hand*11;"
    "v.frame=(v.u<0.14?0:(v.u<0.46?1:(v.u<0.74?2:(v.u<0.9?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.77+.29*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:sapphire_column",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/sapphire_column"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.823
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 48
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.43-v.emitter_age"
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
