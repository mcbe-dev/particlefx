"""건배 · 잔이 부딪힌 한 점에서 짧은 금빛 선이 반짝이고 맑은 술방울이 양쪽으로 한 번 튑니다."""
from pixels import sprite, strip

TAGS = ['burst', 'glow']
PREVIEW = {'width': 3.25, 'height': 3.15, 'focus_z': 0.0, 'body': False, 'floor': 1.09, 'every': 1.37}
SECONDS = 2.74
COLORS = {'c': 'e69b23', 'd': 'ffd85b', 'e': 'fff6be', 'f': 'fffff3', 'g': '94d9ea', 'x': 'dcffff'}
TILES = [
    (1, 1, """
..e.
.efe
eed.
.c..
"""),
    (1, 1, """
.f.
efe
.e.
"""),
    (1, 2, """
e..d
..c.
"""),
    (2, 2, """
d
"""),
    (1, 1, """
.x.
xgg
.gg
"""),
    (2, 2, """
xg
gg
"""),
    (2, 2, """
g.
.g
"""),
    (2, 2, """
g
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 6, 6)


UPDATE = (
    "v.birth=1.23-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,6);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(v.j==0?.092:.139+.051*v.j);"
    "v.d=v.j==0?.42:.53;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.j==0?0:v.hand*(.049+.49*v.e*v.q);"
    "v.y=v.j==0?0:(.29+.16*v.q)*v.s-.23*v.u*v.u;"
    "v.z=.21*v.u*Math.sin(v.a);"
    "v.turn=v.j==0?40*v.u:v.hand*33*v.u;"
    "v.frame=v.j==0?(v.u<.31?0:v.u<.54?1:v.u<.89?2:3):v.u<.32?4:v.u<.57?5:v.u<.89?6:7;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(v.j==0?1.36:.79):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:toast_clink",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/toast_clink"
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
                "max_lifetime": "1.23-v.emitter_age"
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
                    "texture_height": 48,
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
