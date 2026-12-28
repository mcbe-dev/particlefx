"""소금 결정 찌르기 · 오른손의 짧은 찌르기 끝에서 소금 결정이 벌어지며 흰 가루가 손등 쪽으로 되튑니다."""
from pixels import sprite, strip

TAGS = ['burst', 'trail']
PREVIEW = {'width': 4.1, 'height': 3.85, 'focus_z': 0.94, 'body': True, 'floor': 0, 'every': 1.46}
SECONDS = 2.92
COLORS = {'k': '182644', 'a': '285078', 'b': '287ea7', 'c': '27bed0', 'd': '72eef1', 'e': 'c5fbfc', 'f': 'f8ffff'}
TILES = [
    (2, 3, """
.ed.
ccba
"""),
    (1, 2, """
..ff.
.fecb
edba.
"""),
    (1, 2, """
..efe.
efd..b
c...a.
"""),
    (1, 3, """
d..e.
..b..
"""),
    (3, 3, """
c
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.32-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,8);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.ca=Math.cos(v.a);"
    "v.sa=Math.sin(v.a);"
    "v.time=v.t-(.09+.053*v.j);"
    "v.d=0.48;"
    "v.hit=Math.clamp((v.t-.09)*2.92,0,1);"
    "v.returning=Math.clamp((v.t-.51)/(.06+.053*v.j),0,1);"
    "v.x=.37-.32*v.hit+.48*v.sa*v.returning;"
    "v.y=1.09+.13*v.hit+.36*v.ca*v.returning;"
    "v.z=1.04+.82*v.hit-.61*v.returning;"
    "v.turn=-41+91*v.ca*v.returning;"
    "v.frame=v.t<.39?0:(v.t<.54?1:(v.returning<.47?2:(v.returning<.82?3:4)));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.82+.21*v.q):0;"
    "v.x=v.x*.58;"
    "v.y=1.68+(v.y-1.68)*.58;"
    "v.z=v.z*.58;"
    "v.size=v.size*.58;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:salt_needle",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/salt_needle"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.473
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 27
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.32-v.emitter_age"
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
                    "texture_height": 40,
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
