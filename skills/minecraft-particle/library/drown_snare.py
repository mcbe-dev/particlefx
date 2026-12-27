"""수중 감옥 · 두 줄기 물살이 허리와 팔을 동시에 감습니다. 물살이 조여든 뒤 맺혀 있던 기포가 위로 흩어집니다."""
from pixels import sprite, strip

TAGS = ['glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.47}
SECONDS = 4.94
COLORS = {'k': '172f58', 'a': '216298', 'b': '308ec2', 'c': '51c1df', 'd': '8ae4f0', 'e': 'bff8fa', 'f': 'f3ffff'}
TILES = [
    (1, 3, """
.effec.
ecbddcb
ccbbaba
"""),
    (1, 3, """
.deefdc.
efebbcbb
ccb..bb.
"""),
    (2, 3, """
.fee..
de..c.
d..cd.
.bbb..
"""),
    (2, 4, """
e...d.
..b..
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.35-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,15);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.i=Math.floor(v.j/2);"
    "v.time=v.t-(.119+.113*v.i);"
    "v.d=1.75-.086*v.i;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.ang=45*v.i+180*Math.mod(v.j,2)+318*v.u;"
    "v.close=Math.clamp((v.u-0)/.4,0,1);"
    "v.lift=Math.clamp((v.u-.61)/.39,0,1);"
    "v.rad=1.17-.64*v.close+.381*v.lift;"
    "v.x=Math.cos(v.ang)*v.rad;"
    "v.y=.16+.081*v.i+.19*v.close+.27*v.lift;"
    "v.z=Math.sin(v.ang)*v.rad*(1-.62*v.lift);"
    "v.turn=0;"
    "v.frame=(v.u<0.18?0:(v.u<0.59?1:(v.u<0.89?2:3)));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.09):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:drown_snare",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/drown_snare"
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
                "max_lifetime": "2.35-v.emitter_age"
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
            }
        }
    }
}
