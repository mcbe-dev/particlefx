"""해저 열수 분출 · 해저 틈에서 검은 광물 연기가 가늘게 뻗습니다. 위쪽에서 물살에 걸려 옆으로 퍼질 때 가루가 떨어집니다."""
from pixels import sprite, strip

TAGS = ['cloud']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.94}
SECONDS = 5.88
COLORS = {'k': '181426', 'a': '282638', 'b': '383a4c', 'c': '465564', 'd': '5e777e', 'e': '819b98', 'f': 'a9bfc4', 'g': 'd68c44'}
TILES = [
    (3, 4, """
.gb.
bba.
"""),
    (2, 3, """
.acb.
cbkaa
.akka
"""),
    (2, 3, """
.bcbc.
bkaabc
cabkak
.aaka.
"""),
    (1, 3, """
.dcd.c.
cb..bbd
.ca..aa
"""),
    (2, 4, """
d...c
..b.a
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.82-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,13);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.11+.086*v.j);"
    "v.d=1.26+.12*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.spill=Math.clamp((v.u-.48)/.52,0,1);"
    "v.x=.08*v.hand+.081*Math.sin(v.a+347*v.u)+(.57+.31*v.r)*v.spill;"
    "v.y=.109+(1.71+.36*v.r)*v.e-(v.j<7?.51:.13)*v.spill*v.spill;"
    "v.z=1.47+.139*Math.sin(v.a)*v.e;"
    "v.turn=v.hand*37*v.u;"
    "v.frame=(v.u<0.13?0:(v.u<0.32?1:(v.u<0.57?2:(v.u<0.84?3:4))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(.71+.47*v.e):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:black_smoker",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/black_smoker"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.723
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 42
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.82-v.emitter_age"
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
            },
            "minecraft:particle_appearance_lighting": {}
        }
    }
}
