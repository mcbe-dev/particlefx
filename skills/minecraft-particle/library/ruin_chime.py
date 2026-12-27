"""유적 공명 · 세 돌기둥 위에 청록빛 문자가 하나씩 켜집니다. 마지막 문자가 켜지면 셋이 동시에 하얗게 빛납니다."""
from pixels import sprite, strip

TAGS = ['glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.61}
SECONDS = 5.22
COLORS = {'k': '173240', 'a': '175866', 'b': '218e8d', 'c': '32b391', 'd': '6fdcaa', 'e': 'c1f9ce', 'f': 'f7ffe4'}
TILES = [
    (1, 2, """
.dc..
.cb..
.bba.
"""),
    (1, 1, """
.eed.
ed..c
cedec
.a.cb
.ccb.
"""),
    (1, 1, """
.fff.
ff..e
ffffe
.d.fe
.eee.
"""),
    (1, 3, """
e..c.
..d.a
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.49-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,2);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(.133+.421*v.j);"
    "v.d=2.12-.421*v.j;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=(v.j-1)*.74;"
    "v.y=.841+.19*Math.sin(180*v.u);"
    "v.z=0;"
    "v.turn=120*v.j;"
    "v.frame=v.u<.16?0:(v.t<1.39?1:(v.t<1.7?2:(v.t<1.97?1:3)));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.62):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:ruin_chime",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/ruin_chime"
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
                "max_lifetime": "2.49-v.emitter_age"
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
                    "texture_height": 32,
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
