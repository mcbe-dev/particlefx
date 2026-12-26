"""물살 가르기 · 시전자 앞에서 물결이 양쪽으로 갈라지며 전진하고, 꼭대기부터 물방울로 흩어집니다."""
from pixels import sprite, strip

TAGS = ['trail', 'burst']
PREVIEW = {'width': 6.65, 'height': 3.85, 'focus_z': 2.16, 'body': True, 'floor': 0, 'every': 2.18}
SECONDS = 4.36
COLORS = {'k': '183563', 'a': '22549a', 'b': '247bd0', 'c': '229ce2', 'd': '5ad9fb', 'e': 'b2f3ff', 'f': 'f9ffff'}
TILES = [
    (4, 6, """
.....ff...
....eedf..
..feddded.
.edcccbccb
..cbabb...
"""),
    (3, 4, """
........ff..
......ffeee.
.....feddcff
....fedccbd.
...feddcb...
..fddccb..d.
.fedccbb.dc.
.edccbbcccb.
.dcbbaabcab.
..bba..ba...
"""),
    (1, 2, """
.........fff..
.......ffeeeff
......feddd..e
.....fedccd...
.....edccc....
....fedcbcd...
...fedccbcc..e.
...edccbbd..d.
..fddcbba..cb.
.fedccbb..ddb.
.edccbb..dccb.
..dbba...cba..
..aba....ba...
"""),
    (2, 4, """
.........ff...
......e...dd..
....fe..d...f.
....ed.c......
...fdc....e...
....dc........
..edd.b...d...
..dd.....dc...
.dc.b...cc....
.bc.....b.....
"""),
    (2, 5, """
......e......
..d........f.
.....c.......
..........d..
..d......c...
.c...........
.......c.....
"""),
    (5, 7, """
..d.....
......e.
....c...
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 18, 18)


UPDATE = (
    "v.birth=2.04-v.particle_lifetime;"
    "v.id=Math.clamp(Math.floor(v.birth*30-0.001),0,31);"
    "v.j=Math.floor(v.id/2);"
    "v.side=1-2*Math.mod(v.id,2);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.time=v.t-(.19+.14*v.i);"
    "v.d=.74;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.hand*(.32+.69*v.e+.2*v.u);"
    "v.y=(.21+.54*v.s+.085*Math.mod(v.i,2));"
    "v.z=.72+.48*v.i+.56*v.u;"
    "v.turn=0;"
    "v.frame=v.u<.12?0:(v.u<.29?1:(v.u<.57?2:(v.u<.72?3:(v.u<.87?4:5))));"
    "v.flip=-v.hand*v.side;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.13):0;"
    "v.axis=v.h-90+8*v.hand;"
    "v.pitch=25;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:split_current",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/split_current"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 1.07667
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 64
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
                    "0.5625*v.size",
                    "0.5625*v.size"
                ],
                "facing_camera_mode": "direction_z",
                "uv": {
                    "texture_width": 18,
                    "texture_height": 108,
                    "uv": [
                        "v.flip<0?18:0",
                        "18*v.frame"
                    ],
                    "uv_size": [
                        "18*v.flip",
                        18
                    ]
                },
                "direction": {
                    "mode": "custom",
                    "custom_direction": [
                        "-v.side*Math.sin(v.axis)*Math.cos(v.pitch)",
                        "v.side*Math.sin(v.pitch)",
                        "v.side*Math.cos(v.axis)*Math.cos(v.pitch)"
                    ]
                }
            }
        }
    }
}
