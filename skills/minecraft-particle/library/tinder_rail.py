"""화약 한 줌 · 손에서 흩뿌린 검은 화약이 땅에 차례로 닿고 가장 가까운 가루부터 불이 붙어 멀리 번집니다."""
from pixels import sprite, strip

TAGS = ['trail', 'glow']
PREVIEW = {'width': 5.68, 'height': 3.85, 'focus_z': 1.69, 'body': True, 'floor': 0, 'every': 2.08}
SECONDS = 4.16
COLORS = {'k': '34243c', 'a': '77304a', 'b': 'c14040', 'c': 'ff7337', 'd': 'ffb833', 'e': 'fff195', 'f': 'fffff7', 'g': '514248', 'x': '8e8076'}
TILES = [
    (1, 2, """
.xg
ga.
"""),
    (1, 1, """
.x..
ggga
.ak.
"""),
    (1, 1, """
.c..
cda.
gka.
"""),
    (1, 1, """
..e.
.edf
ecd.
ba..
"""),
    (1, 2, """
.de
dc.
"""),
    (2, 2, """
.b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 6, 6)


UPDATE = (
    "v.birth=1.94-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,14);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.ca=Math.cos(v.a);"
    "v.sa=Math.sin(v.a);"
    "v.time=v.t-(.07+.056*v.j);"
    "v.d=0.84;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.l=1-v.u;"
    "v.land=Math.min(1,8.18*v.u*v.u);"
    "v.burn=Math.sin(180*Math.clamp((v.u-.41)/.59,0,1));"
    "v.x=.32*v.l+.26*v.sa;"
    "v.y=1.13-.97*v.land+.39*v.burn*v.q;"
    "v.z=.98+(.99+.105*v.j)*v.land;"
    "v.turn=59*v.ca*(1-v.land);"
    "v.frame=(v.u<0.14?0:(v.u<0.38?1:(v.u<0.49?2:(v.u<0.69?3:(v.u<0.86?4:5)))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.79+.22*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:tinder_rail",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/tinder_rail"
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
                "max_lifetime": "1.94-v.emitter_age"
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
                    "0.1875*v.size",
                    "0.1875*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 6,
                    "texture_height": 36,
                    "uv": [
                        "v.flip<0?6:0",
                        "6*v.frame"
                    ],
                    "uv_size": [
                        "6*v.flip",
                        6
                    ]
                }
            }
        }
    }
}
