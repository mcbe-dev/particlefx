"""종유석 물방울 · 천장 끝의 물방울이 늘어지다 똑 떨어집니다. 바닥에 닿으면 낮고 넓게 튑니다."""
from pixels import sprite, strip

TAGS = ['drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.63}
SECONDS = 5.26
COLORS = {'k': '172f58', 'a': '216298', 'b': '308ec2', 'c': '51c1df', 'd': '8ae4f0', 'e': 'bff8fa', 'f': 'f3ffff'}
TILES = [
    (4, 5, """
.dd.
.ca.
"""),
    (4, 4, """
.dd.
.fb.
.ca.
"""),
    (3, 3, """
..d..
..b..
.efc.
.dca.
..b..
"""),
    (4, 4, """
.ec.
efd.
.cb.
"""),
    (3, 4, """
..f..
edffc
bcdaa
"""),
    (1, 4, """
f......e.
.d....c..
..cfed...
.da...ba.
"""),
    (1, 4, """
e.......d
...b..e..
.a.....b.
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 12, 12)


UPDATE = (
    "v.birth=2.51-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,2);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.a=137.51*v.j;"
    "v.time=v.t-(.08+.49*v.j);"
    "v.d=1.28;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.drop=Math.clamp((v.u-.43)/.28,0,1);"
    "v.x=.58*v.hand*(v.j==0?0:1);"
    "v.y=.08+1.91*(1-v.drop*v.drop)-.041*Math.sin(180*Math.min(1,v.u/.43));"
    "v.z=.35*Math.cos(v.a);"
    "v.turn=0;"
    "v.frame=(v.u<0.18?0:(v.u<0.36?1:(v.u<0.44?2:(v.u<0.71?3:(v.u<0.78?4:(v.u<0.91?5:6))))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.88):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:karst_drip",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/karst_drip"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.173
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 9
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.51-v.emitter_age"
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
                    "0.375*v.size",
                    "0.375*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 12,
                    "texture_height": 84,
                    "uv": [
                        "v.flip<0?12:0",
                        "12*v.frame"
                    ],
                    "uv_size": [
                        "12*v.flip",
                        12
                    ]
                }
            },
            "minecraft:particle_appearance_lighting": {}
        }
    }
}
