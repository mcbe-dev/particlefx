"""짐 과적 · 걷기 힘들어진 캐릭터의 어깨 양쪽에서 갈색 끈이 아래로 처지고 굵은 주홍 화살표가 따라 내려갑니다."""
from pixels import sprite, strip

TAGS = ['icon', 'drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.81}
SECONDS = 3.62
COLORS = {'a': '67422c', 'b': '9e6c42', 'c': 'c8985a', 'd': 'edc886', 'g': 'f0512b', 'x': 'ff9838', 'y': 'ffe574'}
TILES = [
    (3, 2, """
dc
bb
ca
"""),
    (2, 2, """
dc.
cb.
.ba
.ca
"""),
    (2, 1, """
.dc.
.cb.
.ba.
.ba.
.ca.
.ab.
"""),
    (2, 2, """
c..
.a.
.b.
.a.
"""),
    (2, 2, """
.xy.
.xg.
yxxg
.gg.
"""),
    (1, 1, """
..yx..
..xg..
..xg..
yxxgxg
.gxgg.
..gg..
"""),
    (1, 2, """
.x..g.
..g...
..b...
"""),
    (3, 3, """
b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.67-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,3);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.time=v.t-(.12+.28*v.i);"
    "v.d=1.04;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.x=v.hand*(.39+.25*v.i);"
    "v.y=v.i==0?1.32-.24*v.e:1.47-.75*v.u;"
    "v.z=v.i==0?-.18:.05;"
    "v.turn=0;"
    "v.frame=v.i==0?(v.u<.17?0:v.u<.53?1:v.u<.73?2:v.u<.92?3:7):(v.u<.17?4:v.u<.77?5:v.u<.95?6:7);"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:pack_overload",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/pack_overload"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.223
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 12
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.67-v.emitter_age"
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
                    "texture_height": 64,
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
