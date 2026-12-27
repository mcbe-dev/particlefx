"""야광봉 교차 · 양손의 두 야광봉이 빠르게 엇갈리며 자홍색과 하늘색 잔상을 남기고 좌우로 크게 열립니다."""
from pixels import sprite, strip

TAGS = ['trail', 'glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.923}
SECONDS = 3.846
COLORS = {'a': '2b4466', 'b': '406b96', 'c': '68adce', 'd': '99e2e8', 'e': 'd4fcf8', 'g': 'f764ca', 'x': 'ffbcda'}
TILES = [
    (4, 3, """
ee
dd
cc
"""),
    (4, 1, """
de
de
de
de
de
cb
ab
"""),
    (4, 1, """
xg
xg
xg
xg
xg
gb
ab
"""),
    (4, 2, """
d
d
d
c
c
c
"""),
    (4, 2, """
g
g
g
g
g
g
"""),
    (4, 2, """
e
.
d
.
c
"""),
    (4, 2, """
x
.
g
.
g
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=1.783-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,11);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.time=v.t-(v.j<2?.11:.239+.171*v.i);"
    "v.d=v.j<2?1.384:.391;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.r=v.j<2?360*v.u:73*v.i+67;"
    "v.x=v.hand*(.311+.413*Math.cos(v.r));"
    "v.y=1.172+.328*Math.sin(v.r*.5)+.131*v.hand;"
    "v.z=.387+.052*v.hand;"
    "v.turn=v.hand*(74*Math.sin(v.r)+11);"
    "v.frame=v.j<2?(v.u<.14?0:v.u<.91?1+v.j:5+v.j):v.u<.54?3+Math.mod(v.j,2):5+Math.mod(v.j,2);"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(v.j<2?1.173:.912):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:rave_pulse",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/rave_pulse"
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
                "max_lifetime": "1.783-v.emitter_age"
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
                    "texture_height": 70,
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
