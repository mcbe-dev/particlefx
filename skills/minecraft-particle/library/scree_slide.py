"""잔돌 사태 · 사면 한쪽에서 떨어진 돌이 바닥을 치고 앞으로 튀며 작은 부스러기로 갈라집니다."""
from pixels import sprite, strip

TAGS = ['burst']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.48}
SECONDS = 4.96
COLORS = {'k': '22222f', 'a': '3c4055', 'b': '595d75', 'c': '7c8298', 'd': 'a4acc0', 'e': 'c8d2e1', 'f': 'f3f8fe'}
TILES = [
    (1, 2, """
.ded.
dcbcc
cbbba
.aaka
"""),
    (1, 2, """
..dc.
.bcb.
.abb.
"""),
    (1, 2, """
.cb..a
bba...
....ba
"""),
    (1, 3, """
c....b
.aa...
"""),
    (2, 3, """
a..c
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.36-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,14);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.09+.065*v.j);"
    "v.d=.86+.21*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.fall=Math.min(1,v.u/.41);"
    "v.jump=Math.clamp((v.u-.41)/.36,0,1);"
    "v.x=1.14*Math.cos(v.a)+.14*v.s;"
    "v.y=.084+1.39*(1-v.fall*v.fall)+.38*Math.sin(180*v.jump);"
    "v.z=-.69+1.71*v.u;"
    "v.turn=v.a+390*v.u;"
    "v.frame=(v.u<0.38?0:(v.u<0.59?1:(v.u<0.75?2:(v.u<0.87?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.71+.46*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:scree_slide",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/scree_slide"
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
                "max_lifetime": "2.36-v.emitter_age"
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
            },
            "minecraft:particle_appearance_lighting": {}
        }
    }
}
