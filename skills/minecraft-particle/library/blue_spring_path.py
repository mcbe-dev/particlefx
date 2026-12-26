"""해저 야광 물길 · 캄캄한 해저 바닥 양쪽에 푸른 불빛이 맺힙니다. 두 불빛 사이에서 작은 기포가 올라오며 다음 지점을 비춥니다."""
from pixels import sprite, strip

TAGS = ['glow']
PREVIEW = {'width': 5.41, 'height': 3.85, 'focus_z': 1.54, 'body': True, 'floor': 0, 'every': 3.38}
SECONDS = 6.76
COLORS = {'k': '172f58', 'a': '216298', 'b': '308ec2', 'c': '51c1df', 'd': '8ae4f0', 'e': 'bff8fa', 'f': 'f3ffff'}
TILES = [
    (2, 3, """
.cc.
dbb.
"""),
    (1, 2, """
.ffe.
ecdc.
.db..
"""),
    (2, 2, """
.ef.
e..c
.db.
"""),
    (2, 3, """
e..d
..c.
"""),
    (1, 3, """
.c..d
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=3.26-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,13);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.12+.217*v.i);"
    "v.d=1.49+.09*v.r;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.up=Math.clamp((v.u-.29)/.71,0,1);"
    "v.x=v.hand*(.52-.34*v.up)+.041*Math.sin(v.a+510*v.u)*v.up;"
    "v.y=.072+(.58+.34*v.r)*v.up;"
    "v.z=.63+.412*v.i+.13*v.up;"
    "v.turn=0;"
    "v.frame=(v.u<0.09?0:(v.u<0.31?1:(v.u<0.74?2:(v.u<0.88?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.77+.29*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:blue_spring_path",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/blue_spring_path"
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
                "max_lifetime": "3.26-v.emitter_age"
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
