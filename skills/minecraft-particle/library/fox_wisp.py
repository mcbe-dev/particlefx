"""여우불 꼬리 · 허리 뒤에서 모인 불티 세 갈래가 여우 꼬리처럼 벌어지고 끝부터 푸른 불이 붙습니다."""
from pixels import sprite, strip

TAGS = ['magic', 'trail']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.147}
SECONDS = 4.294
COLORS = {'a': '7f1c2e', 'b': 'd53822', 'c': 'ff7929', 'd': 'ffc43e', 'e': 'ffffa2', 'g': '72e9f9', 'x': '4594f2'}
TILES = [
    (3, 3, """
dc
ba
"""),
    (2, 2, """
.dc
dcb
.ba
"""),
    (1, 1, """
...d.
..edc
.dccb
dcbc.
ba...
"""),
    (1, 1, """
...g.
..ggx
.xdcb
ccbb.
ba...
"""),
    (2, 2, """
..g.
.gxd
dxb.
b...
"""),
    (1, 3, """
x...g
.c.b.
"""),
    (2, 3, """
x.c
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
    "v.birth=2.007-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,8);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.time=v.t-(.164+.177*Math.floor(v.j/3));"
    "v.d=1.22;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=(.313+.226*Math.floor(v.j/3))*(Math.mod(v.j,3)-1)*Math.min(1,v.e*1.33)+.087*Math.sin(588*v.u+16*v.j);"
    "v.y=.637+.186*Math.floor(v.j/3)*v.e+.211*v.s;"
    "v.z=-.24-.219*Math.floor(v.j/3)*v.u;"
    "v.turn=37*Math.cos(642*v.u+v.a);"
    "v.frame=(v.u<0.12?0:(v.u<0.24?1:(v.u<0.4?2:(v.u<0.61?3:(v.u<0.74?4:(v.u<0.84?5:(v.u<0.93?6:7)))))));"
    "v.flip=Math.mod(v.j,3)>1?-1:1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.209):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:fox_wisp",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/fox_wisp"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.473
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 27
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.007-v.emitter_age"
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
