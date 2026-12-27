"""설치 방향 · 중앙 블록에서 세 면의 점선이 걷힙니다. 실제로 놓일 방향만 선명한 푸른 화살표로 늘어납니다."""
from pixels import sprite, strip

TAGS = ['trail']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.23}
SECONDS = 4.46
COLORS = {'k': '172f58', 'a': '216298', 'b': '308ec2', 'c': '51c1df', 'd': '8ae4f0', 'e': 'bff8fa', 'f': 'f3ffff'}
TILES = [
    (2, 4, """
.d...d
.d...d
"""),
    (1, 1, """
...f...
..eff..
.eeffe.
edefede
..efe..
..ede..
..ede..
"""),
    (2, 4, """
c....b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.11-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,7);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(.118+.077*v.j);"
    "v.d=1.66-.065*v.j;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.ang=Math.mod(v.j,4)*90;"
    "v.rad=.316+.39*Math.floor(v.j/4)+.291*v.e;"
    "v.x=Math.cos(v.ang)*v.rad;"
    "v.y=.022+.001*v.j;"
    "v.z=Math.sin(v.ang)*v.rad;"
    "v.turn=90-v.h+v.ang-90;"
    "v.frame=Math.mod(v.j,4)==1?(v.t<.79?0:1):(v.t<.76?0:2);"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(Math.mod(v.j,4)!=1&&v.t>1.01?0:1.41):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:build_axis",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/build_axis"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.423
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 24
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.11-v.emitter_age"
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
                "facing_camera_mode": "direction_z",
                "uv": {
                    "texture_width": 10,
                    "texture_height": 30,
                    "uv": [
                        "v.flip<0?10:0",
                        "10*v.frame"
                    ],
                    "uv_size": [
                        "10*v.flip",
                        10
                    ]
                },
                "direction": {
                    "mode": "custom",
                    "custom_direction": [
                        0,
                        -1,
                        0
                    ]
                }
            }
        }
    }
}
