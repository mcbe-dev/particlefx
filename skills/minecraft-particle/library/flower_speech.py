"""꽃을 피우는 말 · 작은 꽃봉오리가 입가에서 단어를 따라 하나씩 튀어나옵니다. 멀리 간 순서대로 꽃잎이 활짝 펴집니다."""
from pixels import sprite, strip

TAGS = ['drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.171}
SECONDS = 4.342
COLORS = {'b': 'cc3c58', 'c': 'ff7982', 'd': 'ffa687', 'g': '7fb254', 'x': 'f7d056'}
TILES = [
    (3, 3, """
cd.
bcg
gg.
"""),
    (2, 3, """
.ddc.
dcccb
.ccb.
.gg..
"""),
    (2, 2, """
..dc..
dcccdc
ccxxcb
.dccd.
..gg..
"""),
    (1, 1, """
..dd...
ddcc.dd
dccxccc
.cxxxc.
dccxcdd
.dd.cc.
...gg..
"""),
    (2, 3, """
d...d.
..x..c
c....g
"""),
    (2, 4, """
d...c.
..g...
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.031-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,2);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.time=v.t-(.079+.269*v.j);"
    "v.d=1.158;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.x=.096+1.053*v.u;"
    "v.y=1.469+.218*v.s+.093*v.u-.149*v.j;"
    "v.z=.328+.211*v.u;"
    "v.turn=v.hand*(18-37*v.u);"
    "v.frame=(v.u<0.16?0:(v.u<0.31?1:(v.u<0.49?2:(v.u<0.73?3:(v.u<0.86?4:5)))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.916-.111*v.j):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:flower_speech",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/flower_speech"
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
                "max_lifetime": "2.031-v.emitter_age"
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
            }
        }
    }
}
