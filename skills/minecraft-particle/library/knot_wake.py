"""고속 항적 · 뒤쪽 물보라가 흰 꽈배기 모양으로 꼬여 길게 늘어집니다. 추진이 멎으며 두 갈래로 풀립니다."""
from pixels import sprite, strip

TAGS = ['trail']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.49}
SECONDS = 4.98
COLORS = {'k': '172f58', 'a': '216298', 'b': '308ec2', 'c': '51c1df', 'd': '8ae4f0', 'e': 'bff8fa', 'f': 'f3ffff'}
TILES = [
    (1, 4, """
.fdeef.
deecbba
"""),
    (1, 4, """
.ffeede
edcdcba
"""),
    (1, 4, """
.ef..ed
cc..bba
"""),
    (1, 4, """
.d..c.c
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.37-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,15);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.134+.136*v.i);"
    "v.d=1.14+.114*v.r;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.tail=Math.clamp((v.u-.57)/.43,0,1);"
    "v.x=v.hand*(.24*Math.cos(549*v.u)+.67*v.tail);"
    "v.y=.268+.142*v.hand*Math.sin(549*v.u);"
    "v.z=-.099-2.36*v.u;"
    "v.turn=v.hand*33*Math.sin(551*v.u);"
    "v.frame=(v.u<0.21?0:(v.u<0.46?1:(v.u<0.81?2:3)));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.09):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:knot_wake",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/knot_wake"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.823
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 48
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.37-v.emitter_age"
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
                    "texture_height": 40,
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
