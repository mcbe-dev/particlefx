"""개장 축하 · 가운데 매듭이 잘리는 순간 색종이 두 다발이 양쪽 위로 터지고 잘린 리본 끝은 아래로 말립니다."""
from pixels import sprite, strip

TAGS = ['burst', 'drift']
PREVIEW = {'width': 3.25, 'height': 3.15, 'focus_z': 0.0, 'body': False, 'floor': 1.02, 'every': 2.18}
SECONDS = 4.36
COLORS = {'a': '8b224a', 'b': 'cc3c58', 'c': 'ff7982', 'd': 'ffa687', 'e': 'ffe2a9', 'g': '1d9e96', 'x': '72dbbb', 'y': 'ffd16a'}
TILES = [
    (1, 1, """
edc
dcb
.ba.
"""),
    (1, 1, """
ed..
.dc.
..cb
..ba
"""),
    (1, 1, """
.dc.
.cb.
cb..
.a..
"""),
    (1, 2, """
e..c
"""),
    (2, 2, """
d
"""),
    (2, 2, """
xx
gg
"""),
    (2, 2, """
x
g
"""),
    (2, 2, """
g
"""),
    (2, 2, """
yy
dc
"""),
    (2, 2, """
y
c
"""),
    (2, 2, """
c
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 6, 6)


UPDATE = (
    "v.birth=2.04-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,13);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(v.j<2?.11:.31+.068*v.i);"
    "v.d=v.j<2?.91:.79+.35*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.hand*(v.j<2?.076+.71*v.e:.21+(.46+.59*v.q)*v.e);"
    "v.y=v.j<2?-.81*v.u*v.u:(.41+.76*v.q)*v.s-.52*v.u*v.u;"
    "v.z=.39*v.e*Math.sin(v.a);"
    "v.turn=v.hand*(27+307*v.u);"
    "v.frame=v.j<2?(v.u<.23?0:v.u<.41?1:v.u<.68?2:v.u<.9?3:4):(Math.mod(v.i,2)==0?5:8)+Math.min(2,Math.floor(3*v.u));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(v.j<2?1.11:1.34):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:ribbon_cut",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/ribbon_cut"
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
                "max_lifetime": "2.04-v.emitter_age"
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
                    "texture_height": 66,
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
