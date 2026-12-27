"""수중 음파 탐지 · 잠수부의 양팔 앞에서 물결 무늬가 넓게 벌어집니다. 멀리 있던 물체에 닿은 순간 흰 잔상이 되돌아옵니다."""
from pixels import sprite, strip

TAGS = ['glow']
PREVIEW = {'width': 4.51, 'height': 3.85, 'focus_z': 1.11, 'body': True, 'floor': 0, 'every': 2.61}
SECONDS = 5.22
COLORS = {'k': '172f58', 'a': '216298', 'b': '308ec2', 'c': '51c1df', 'd': '8ae4f0', 'e': 'bff8fa', 'f': 'f3ffff'}
TILES = [
    (2, 2, """
.ec..
.ec..
..ed.
..cd.
.ec..
.dc..
"""),
    (2, 1, """
.fed..
..eed.
...dec
....ed
...dce
..eec.
.ddc..
"""),
    (2, 4, """
.ee..e
dc..ce
"""),
    (2, 4, """
c...d
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.49-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,5);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.134+.259*v.i);"
    "v.d=1.49+.084*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.send=Math.clamp((v.u-0)/.51,0,1);"
    "v.echo=Math.clamp((v.u-.53)/.47,0,1);"
    "v.x=v.hand*(.312+.57*v.send-.49*v.echo);"
    "v.y=.59+.149*v.i;"
    "v.z=.29+1.77*v.send-1.16*v.echo;"
    "v.turn=0;"
    "v.frame=(v.u<0.21?0:(v.u<0.51?1:(v.u<0.81?2:3)));"
    "v.flip=-v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.29):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:water_bell",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/water_bell"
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
                "max_lifetime": "2.49-v.emitter_age"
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
