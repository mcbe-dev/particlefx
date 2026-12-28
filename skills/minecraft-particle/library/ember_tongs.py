"""불씨 집어던지기 · 오른손이 앞에 떠 있는 불씨를 순서대로 집어 들고 세 덩이를 곧바로 적에게 튕겨 냅니다."""
from pixels import sprite, strip

TAGS = ['trail', 'glow']
PREVIEW = {'width': 5.78, 'height': 3.85, 'focus_z': 1.74, 'body': True, 'floor': 0, 'every': 2.14}
SECONDS = 4.28
COLORS = {'k': '34243c', 'a': '77304a', 'b': 'c14040', 'c': 'ff7337', 'd': 'ffb833', 'e': 'fff195', 'f': 'fffff7'}
TILES = [
    (2, 3, """
.c.
cba.
"""),
    (2, 2, """
.ed.
dcb
ba.
"""),
    (1, 2, """
.ffe.
eedcb
.cca.
"""),
    (2, 2, """
.fe.
.edc
cc..
"""),
    (2, 3, """
.d.
b..
"""),
    (3, 3, """
c
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.0-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,8);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.ca=Math.cos(v.a);"
    "v.sa=Math.sin(v.a);"
    "v.time=v.t-(.09+.229*Math.floor(v.j/3)+.06*Math.mod(v.j,3));"
    "v.d=1.09;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.take=Math.max(0,1-3.33*v.u);"
    "v.throw=Math.max(0,(v.u-.41)/.59);"
    "v.x=.37+v.ca*(.36*v.take+.38*v.throw*v.throw);"
    "v.y=1.17-.52*v.take+.19*v.s+.2*v.sa*v.throw;"
    "v.z=1.04+.49*v.take+2.41*v.throw;"
    "v.turn=v.sa*(26+72*v.throw);"
    "v.frame=(v.u<0.19?0:(v.u<0.31?1:(v.u<0.48?2:(v.u<0.71?3:(v.u<0.88?4:5)))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.12-.18*Math.mod(v.j,3)):0;"
    "v.reach=(.66+.34*v.throw);"
    "v.x=v.x*v.reach;"
    "v.y=1.68+(v.y-1.68)*v.reach;"
    "v.z=v.z*v.reach;"
    "v.size=v.size*v.reach;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:ember_tongs",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/ember_tongs"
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
                "max_lifetime": "2.0-v.emitter_age"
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
                    "texture_height": 48,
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
