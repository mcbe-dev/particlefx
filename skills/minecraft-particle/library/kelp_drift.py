"""해초 수류 · 물풀의 잎이 물살에 따라 휘어졌다 제자리로 돌아옵니다."""
from pixels import sprite, strip

TAGS = ['drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 3.14}
SECONDS = 6.28
COLORS = {'k': '173240', 'a': '175866', 'b': '218e8d', 'c': '32b391', 'd': '6fdcaa', 'e': 'c1f9ce', 'f': 'f7ffe4'}
TILES = [
    (3, 6, """
..d.
.cc.
.ab.
"""),
    (2, 3, """
...dd.
..dcc.
.cb...
..cc..
..ab..
..aa..
"""),
    (2, 3, """
..dd..
.cdb..
.c..d.
.b.cd.
..ba..
..aa..
"""),
    (2, 3, """
....ed
..dcb.
..b...
.cb...
..ab..
..aa..
"""),
    (1, 4, """
.....ed.
....dcb.
..bcb...
..cc....
..aa....
"""),
    (2, 7, """
..b..
.a...
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=3.02-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,10);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.1+.068*v.j);"
    "v.d=1.91+.12*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=1.09*Math.cos(v.a);"
    "v.y=.014+0.25*(.97+.72*v.r);"
    "v.z=.71*Math.sin(v.a);"
    "v.turn=0;"
    "v.frame=(v.u<0.1?0:(v.u<0.2?1:(v.u<0.33?2:(v.u<0.43?3:(v.u<0.56?4:(v.u<0.68?3:(v.u<0.79?2:(v.u<0.91?1:5))))))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.97+.72*v.r):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:kelp_drift",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/kelp_drift"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.573
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 33
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "3.02-v.emitter_age"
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
                    "0.3125*v.size",
                    "0.3125*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 10,
                    "texture_height": 60,
                    "uv": [
                        "v.flip<0?10:0",
                        "10*v.frame"
                    ],
                    "uv_size": [
                        "10*v.flip",
                        10
                    ]
                }
            },
            "minecraft:particle_appearance_lighting": {}
        }
    }
}
