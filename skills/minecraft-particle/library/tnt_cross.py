"""십자 폭발 예고 · 폭발이 지나갈 네 방향을 따라 노란 화살촉이 붉게 물듭니다. 폭발 직전 가장자리부터 하얗게 번쩍입니다."""
from pixels import sprite, strip

TAGS = ['glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.42}
SECONDS = 4.84
COLORS = {'k': '35192a', 'a': '75202b', 'b': 'b03826', 'c': 'dc5423', 'd': 'f99c20', 'e': 'ffe064', 'f': 'fff6bb'}
TILES = [
    (1, 3, """
...e...
..eee..
.ee.ee.
ee...ee
"""),
    (1, 2, """
...c...
..cdc..
.cdddc.
ccdedcc
..ded..
..ccc..
"""),
    (1, 2, """
...e...
..efe..
.efffe.
eeefeee
..eee..
..ddd..
"""),
    (1, 4, """
.c...c.
c..d..c
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.3-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,11);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(.127+.066*v.j);"
    "v.d=1.94-.059*v.j;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.ang=90*Math.mod(v.j,4);"
    "v.seg=Math.floor(v.j/4);"
    "v.rad=.37+.429*v.seg+.061*v.s;"
    "v.x=Math.cos(v.ang)*v.rad;"
    "v.y=.022+.001*v.j;"
    "v.z=Math.sin(v.ang)*v.rad;"
    "v.turn=90-v.h+v.ang-90;"
    "v.frame=v.t<.721+.14*v.seg?0:(v.t<1.51-.13*v.seg?1:(v.u<.84?2:3));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.19):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:tnt_cross",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/tnt_cross"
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
                "max_lifetime": "2.3-v.emitter_age"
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
