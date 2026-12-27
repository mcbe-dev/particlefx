"""나선 물작살 · 손앞에서 꼬인 세 줄의 물살이 하나로 합쳐지며 멀리 뻗고 끝에서 기포가 흩어집니다."""
from pixels import sprite, strip

TAGS = ['orbit', 'trail']
PREVIEW = {'width': 6.26, 'height': 3.85, 'focus_z': 1.97, 'body': True, 'floor': 0, 'every': 2.14}
SECONDS = 4.28
COLORS = {'k': '182644', 'a': '285078', 'b': '287ea7', 'c': '27bed0', 'd': '72eef1', 'e': 'c5fbfc', 'f': 'f8ffff'}
TILES = [
    (1, 3, """
....ee.
..eedcb
edcdb..
ccba...
"""),
    (1, 3, """
...eeeed
..ed..ba
edc..ba.
ba......
"""),
    (2, 3, """
.effe.
ed..dc
dc..cb
.baaa.
"""),
    (2, 3, """
..ee.d
d...c.
..b.a.
"""),
    (3, 4, """
d..c
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.0-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,14);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.time=v.t-(.13+.056*v.j);"
    "v.d=0.87;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.l=1-v.u;"
    "v.theta=120*v.j+481*v.u;"
    "v.rad=.49*v.l*v.l+.51*Math.max(0,3*v.u-2);"
    "v.x=Math.cos(v.theta)*v.rad+.33*v.l;"
    "v.y=1.24+Math.sin(v.theta)*v.rad;"
    "v.z=1.14+2.86*v.e;"
    "v.turn=v.theta;"
    "v.frame=(v.u<0.17?0:(v.u<0.43?1:(v.u<0.61?2:(v.u<0.78?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.93+.11*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:foam_corkscrew",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/foam_corkscrew"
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
                    "0.3125*v.size",
                    "0.3125*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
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
                }
            }
        }
    }
}
