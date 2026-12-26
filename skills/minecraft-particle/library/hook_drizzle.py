"""낚아채기 · 멀리서 푸른 갈고리 빛이 쌍으로 오므라들고 시전자 손까지 물보라를 끌어옵니다."""
from pixels import sprite, strip

TAGS = ['trail', 'magic']
PREVIEW = {'width': 5.95, 'height': 3.85, 'focus_z': 1.82, 'body': True, 'floor': 0, 'every': 1.68}
SECONDS = 3.36
COLORS = {'k': '182644', 'a': '285078', 'b': '287ea7', 'c': '27bed0', 'd': '72eef1', 'e': 'c5fbfc', 'f': 'f8ffff'}
TILES = [
    (1, 2, """
..efee..
.efccdb.
efc..dc.
dc...ca.
ca..db..
d..ba...
"""),
    (1, 1, """
..ffee..
.edcbe..
edc..dc.
dc...da.
dc...c..
.dc..a..
..c.....
"""),
    (1, 2, """
..eddc.
.ed..d.
ec...b.
dc....
.db...
"""),
    (2, 3, """
..ed..
.db...
c...b.
"""),
    (3, 4, """
.d..
...b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=1.54-v.particle_lifetime;"
    "v.id=Math.clamp(Math.floor(v.birth*20-0.001),0,15);"
    "v.j=Math.floor(v.id/2);"
    "v.side=1-2*Math.mod(v.id,2);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.a=137.51*v.j;"
    "v.ca=Math.cos(v.a);"
    "v.time=v.t-(.14+.115*v.i);"
    "v.d=0.86;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.hand*(.69-.53*Math.min(1,3*v.u))+.29*v.u;"
    "v.y=.86+.21*v.s+.12*v.ca*v.u;"
    "v.z=3.68-3.02*v.u*v.u;"
    "v.turn=v.hand*(11-49*v.u);"
    "v.frame=(v.u<0.17?0:(v.u<0.5?1:(v.u<0.76?2:(v.u<0.9?3:4))));"
    "v.flip=(v.hand)*v.side;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.16-.16*v.i):0;"
    "v.axis=v.h-90+(v.hand*24);"
    "v.pitch=9;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:hook_drizzle",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/hook_drizzle"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.81
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 48
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.54-v.emitter_age"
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
                "rotation": "v.turn*v.side"
            },
            "minecraft:particle_appearance_billboard": {
                "size": [
                    "0.3125*v.size",
                    "0.3125*v.size"
                ],
                "facing_camera_mode": "direction_z",
                "uv": {
                    "texture_width": 10,
                    "texture_height": 50,
                    "uv": [
                        "v.flip<0?10:0",
                        "10*v.frame"
                    ],
                    "uv_size": [
                        "10*v.flip",
                        10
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
