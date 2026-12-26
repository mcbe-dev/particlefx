"""거울 반사 · 손바닥 앞에 마름모 거울이 번쩍이고 가느다란 은빛 조각들이 적을 향해 되쏘아집니다."""
from pixels import sprite, strip

TAGS = ['magic', 'glow']
PREVIEW = {'width': 6.13, 'height': 3.85, 'focus_z': 1.91, 'body': True, 'floor': 0, 'every': 1.65}
SECONDS = 3.3
COLORS = {'k': '212537', 'a': '424361', 'b': '657191', 'c': '92aed1', 'd': 'b8e3e4', 'e': 'e6fffa', 'f': 'ffffff', 'g': 'af74e2'}
TILES = [
    (1, 1, """
...........
...........
...........
.....b.....
....bac....
...badcc...
....dcc....
.....c.....
...........
...........
...........
"""),
    (1, 1, """
...........
....fde....
...fdecg...
..fdebccg..
.fdebacceg.
.debadccde.
.gbadccdeg.
..gdccdeg..
...gcdeg...
....geg....
...........
"""),
    (1, 1, """
.....f.....
....fde....
...fdecg...
..fdebccg..
.fdebacceg.
fdebadccdeg
.gbadccdeg.
..gdccdeg..
...gcdeg...
....geg....
.....g.....
"""),
    (1, 1, """
...........
...........
...f...g...
..fd...cg..
.fde...ceg.
fdeb...cdeg
.gba...deg.
..gd...eg..
...g...g...
...........
...........
"""),
    (1, 1, """
...........
...........
...........
..f.....g..
.fd.....eg.
fde.....deg
.gb.....eg.
..g.....g..
...........
...........
...........
"""),
    (1, 1, """
...........
...........
...........
...........
...........
f.........g
...........
...........
...........
...........
...........
"""),
    (5, 5, """
.f.
ee.
db.
c..
"""),
    (5, 6, """
.d.
.e.
"""),
    (6, 6, """
d
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 14, 14)


UPDATE = (
    "v.birth=1.51-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,6);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.ca=Math.cos(v.a);"
    "v.sa=Math.sin(v.a);"
    "v.time=v.t-(v.j==0?.14:.46+.022*v.j);"
    "v.d=v.j==0?.57:.6;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=v.j==0?.26:.26+.89*v.ca*v.u;"
    "v.y=v.j==0?1.16:1.16+.52*v.sa*v.u;"
    "v.z=v.j==0?.93:.93+3.04*v.u;"
    "v.turn=v.j==0?13-26*v.u:v.a;"
    "v.frame=v.j==0?(v.u<0.09?0:(v.u<0.19?1:(v.u<0.67?2:(v.u<0.78?3:(v.u<0.9?4:5))))):(v.u<0.67?6:(v.u<0.87?7:8));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(v.j==0?1.05:.93):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:palm_mirror",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/palm_mirror"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.373
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 21
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.51-v.emitter_age"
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
                    "0.4375*v.size",
                    "0.4375*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 14,
                    "texture_height": 126,
                    "uv": [
                        "v.flip<0?14:0",
                        "14*v.frame"
                    ],
                    "uv_size": [
                        "14*v.flip",
                        14
                    ]
                }
            }
        }
    }
}
