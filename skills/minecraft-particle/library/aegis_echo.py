"""보호막 피격 · 맞은 곳에서 푸른 육각 무늬가 번지고 가장자리부터 빛이 꺼집니다."""
from pixels import sprite, strip

TAGS = ['structure', 'glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.32}
SECONDS = 2.64
COLORS = {'k': '19274a', 'a': '205382', 'b': '2878ab', 'c': '35a9d1', 'd': '71e6ff', 'e': 'b8fffa', 'f': 'ffffff'}
TILES = [
    (3, 5, """
....f....
..feef...
.edffde..
ddefefed.
..ddef...
....e....
"""),
    (1, 2, """
.....fff.....
...ffedeff...
.ffdcbbcdef..
feec....cdee.
fec.......cd.
ed.........c.
ed.........c.
ed........bc.
ceb......bcb.
.ccbc...bcc..
...cddddd....
.....ccc.....
"""),
    (1, 2, """
.....fff.....
...ee...dd...
.ee.......dc.
fd.........cb
dc..........b
c...........b
c...........b
c..........bb
cc.........da
.dc.......db.
...db...cb...
.....ccb.....
"""),
    (1, 2, """
.....ed......
...de...cb...
.cd.........b
b...........c
............b
.............
.............
............c
c..........b.
.dc.......b..
....b........
.....cc......
"""),
    (1, 4, """
.....d......
...c........b
.............
.............
.............
............c
b............
....c........
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 16, 16)


UPDATE = (
    "v.birth=1.18-v.particle_lifetime;"
    "v.id=Math.clamp(Math.floor(v.birth*30-0.001),0,13);"
    "v.j=Math.floor(v.id/2);"
    "v.side=1-2*Math.mod(v.id,2);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(v.j==0?0.09:0.17+.041*v.j);"
    "v.d=v.j==0?0.84:0.74-.038*v.j;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.rx=v.j==0?0:0.436*Math.cos(60*v.j);"
    "v.ry=v.j==0?0:0.436*Math.sin(60*v.j);"
    "v.x=v.rx;"
    "v.y=.96+v.ry;"
    "v.z=.85-.27*Math.abs(v.rx)-.06*v.e;"
    "v.turn=0;"
    "v.frame=v.u<.15?0:(v.u<.31?1:(v.u<.7?2:(v.u<.88?3:4)));"
    "v.flip=v.side;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.6):0;"
    "v.axis=v.h-90+41*v.rx;"
    "v.pitch=26*v.ry;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:aegis_echo",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/aegis_echo"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.47667
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 28
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.18-v.emitter_age"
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
                    "0.5*v.size",
                    "0.5*v.size"
                ],
                "facing_camera_mode": "direction_z",
                "uv": {
                    "texture_width": 16,
                    "texture_height": 80,
                    "uv": [
                        "v.flip<0?16:0",
                        "16*v.frame"
                    ],
                    "uv_size": [
                        "16*v.flip",
                        16
                    ]
                },
                "direction": {
                    "mode": "custom",
                    "custom_direction": [
                        "-v.side*Math.sin(v.axis)*Math.cos(v.pitch)",
                        "v.side*Math.sin(v.pitch)",
                        "v.side*Math.cos(v.axis)*Math.cos(v.pitch)"
                    ]
                }
            }
        }
    }
}
