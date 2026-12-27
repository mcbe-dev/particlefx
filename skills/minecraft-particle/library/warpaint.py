"""전투 분장 · 양 뺨 안쪽에서 시작한 붉은 물감이 바깥으로 쓸리고 손을 뗀 끝자리에서 한 방울씩 떨어집니다."""
from pixels import sprite, strip

TAGS = ['trail', 'drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.84}
SECONDS = 3.68
COLORS = {'a': '8b224a', 'b': 'cc3c58', 'c': 'ff7982', 'd': 'ffa687'}
TILES = [
    (2, 3, """
.c.
cb.
"""),
    (2, 3, """
dcc
cbb
"""),
    (1, 3, """
dccbb
ccbaa
"""),
    (1, 3, """
.cbbb
cba.a
"""),
    (2, 3, """
..cb
b..a
"""),
    (3, 3, """
c
b
"""),
    (3, 3, """
a
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.7-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,3);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.time=v.t-(.08+.52*v.i+.117*Math.mod(v.j,2));"
    "v.d=v.i==0?1.28:.63;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.x=v.hand*(v.i==0?.085+.064*Math.min(1,3*v.u):.215+.06*v.u);"
    "v.y=v.i==0?1.526-.043*v.e:1.488-.44*v.u*v.u;"
    "v.z=0.245;"
    "v.turn=v.i==0?v.hand*22:0;"
    "v.frame=v.i==0?(v.u<.11?0:v.u<.22?1:v.u<.67?2:v.u<.8?3:v.u<.93?4:6):(v.u<.78?5:6);"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.58):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:warpaint",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/warpaint"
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
                "max_lifetime": "1.7-v.emitter_age"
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
                    "texture_height": 56,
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
