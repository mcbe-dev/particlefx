"""산성 침식 · 정면의 쇠붙이 위에 연둣빛 산이 끓어오르고 구멍 뚫린 가장자리가 흘러내립니다."""
from pixels import sprite, strip

TAGS = ['magic', 'drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.77, 'body': True, 'floor': 0, 'every': 1.98}
SECONDS = 3.96
COLORS = {'k': '212537', 'a': '424361', 'b': '657191', 'c': '92aed1', 'd': 'b8e3e4', 'e': 'e6fffa', 'f': 'ffffff', 'g': '689234', 'x': 'c4fb43', 'y': 'f6ffd5'}
TILES = [
    (1, 2, """
...ec..
.edccba
dcccbba
ccaba..
.aa....
"""),
    (1, 2, """
...ec..
.edggba
dcgxxba
ccgga..
.aba...
"""),
    (1, 2, """
...gc..
.dgxgba
cgx..ga
baggg..
.aa.g..
"""),
    (1, 2, """
.x....g
.g...ba
ca..ga.
b...x..
.a..g..
"""),
    (1, 3, """
.g...a.
.......
..gx...
"""),
    (4, 4, """
.g
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=1.84-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,5);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.ca=Math.cos(v.a);"
    "v.sa=Math.sin(v.a);"
    "v.time=v.t-(.09+.068*v.j);"
    "v.d=1.13;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=.47*v.ca;"
    "v.y=1.08+.26*v.sa-.55*v.u*v.u*v.u;"
    "v.z=1.34+.16*v.ca;"
    "v.turn=v.sa*23;"
    "v.frame=(v.u<0.11?0:(v.u<0.29?1:(v.u<0.55?2:(v.u<0.77?3:(v.u<0.91?4:5)))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.11-.26*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:acid_bite",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/acid_bite"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.323
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 18
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.84-v.emitter_age"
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
