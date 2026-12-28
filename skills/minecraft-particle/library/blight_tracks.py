"""역병을 옮기는 발걸음 · 발이 닿을 때마다 검은 발자국 안에 초록 농포가 자랍니다. 부풀어 터진 농포에서 세 갈래 얼룩이 바깥으로 번집니다."""
from pixels import sprite, strip

TAGS = ['trail']
PREVIEW = {'width': 5.18, 'height': 3.85, 'focus_z': 1.43, 'body': True, 'floor': 0, 'every': 2.847}
SECONDS = 5.694
COLORS = {'k': '0c272c', 'a': '175346', 'b': '328057', 'c': '5fb84c', 'd': 'abdf46', 'e': 'e0ff62', 'f': 'f4ffd1', 'g': '344232', 'x': '80b42e'}
TILES = [
    (2, 1, """
.aag.
akkga
kggka
akgaa
.kkk.
.....
.akk.
.gak.
"""),
    (2, 1, """
.gka.
agxga
kcddk
akxgg
.gak.
.aak.
.ggk.
"""),
    (2, 2, """
.cdd..
cceexc
cedeec
cgccc.
..ag..
"""),
    (3, 3, """
..e.
xd..
gc..
..cc
"""),
    (2, 4, """
.x..dg
c..x.c
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.727-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,14);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.step=Math.floor(v.j/3);"
    "v.sp=Math.mod(v.j,3);"
    "v.side=1-2*Math.mod(v.step,2);"
    "v.time=v.t-(.116+.261*v.step+.054*v.sp);"
    "v.d=1.399-.04*v.step;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.theta=v.sp*120+45;"
    "v.burst=Math.clamp((v.u-.55)/.449,0,1);"
    "v.x=v.side*.171+Math.cos(v.theta)*.583*v.burst;"
    "v.y=.022+.001*v.j;"
    "v.z=.383+.591*v.step+Math.sin(v.theta)*.535*v.burst;"
    "v.turn=90-v.h+v.burst*v.theta;"
    "v.frame=v.u<.318?0:(v.u<.442?1:(v.u<.599?2:(v.u<.79?3:4)));"
    "v.flip=v.side;"
    "v.size=(v.time>=0&&v.time<v.d)?(v.sp==0||v.burst>0?1.39:0):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:blight_tracks",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/blight_tracks"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.773
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 45
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.727-v.emitter_age"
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
                        0,
                        -1,
                        0
                    ]
                }
            }
        }
    }
}
