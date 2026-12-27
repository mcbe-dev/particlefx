"""순풍 항로 · 지면에 바람깃 문양이 세 줄로 뻗습니다. 가운데 줄이 앞질러 먼 쪽의 꼬리까지 연달아 밝아집니다."""
from pixels import sprite, strip

TAGS = ['trail']
PREVIEW = {'width': 5.06, 'height': 3.85, 'focus_z': 1.37, 'body': False, 'floor': 0, 'every': 2.53}
SECONDS = 5.06
COLORS = {'k': '173240', 'a': '175866', 'b': '218e8d', 'c': '32b391', 'd': '6fdcaa', 'e': 'c1f9ce', 'f': 'f7ffe4'}
TILES = [
    (2, 3, """
...f.
..ed.
.ec..
.c...
"""),
    (1, 2, """
..efe..
.ffffe.
ee..ded
..ec...
..cc...
"""),
    (1, 3, """
.ee..de
e...cd.
...dc..
"""),
    (2, 4, """
.c..e.
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.41-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,11);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.13+.107*v.j);"
    "v.d=1.24+.113*v.r;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.x=(Math.mod(v.j,3)-1)*.557;"
    "v.y=.022+.001*v.j;"
    "v.z=.529*Math.floor(v.j/3)+v.e*(Math.mod(v.j,3)==1?1.23:.471);"
    "v.turn=90-v.h;"
    "v.frame=(v.u<0.19?0:(v.u<0.54?1:(v.u<0.79?2:3)));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.21):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:tailwind_lane",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/tailwind_lane"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.623
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 36
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.41-v.emitter_age"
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
                "facing_camera_mode": "direction_z",
                "uv": {
                    "texture_width": 10,
                    "texture_height": 40,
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
                        0,
                        -1,
                        0
                    ]
                }
            }
        }
    }
}
