"""구상 번개 · 전기가 표면을 타고 튀는 파란 구체가 비틀거리며 수평 이동하다 하얗게 번쩍 터집니다."""
from pixels import sprite, strip

TAGS = ['glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.47}
SECONDS = 4.94
COLORS = {'k': '172f58', 'a': '216298', 'b': '308ec2', 'c': '51c1df', 'd': '8ae4f0', 'e': 'bff8fa', 'f': 'f3ffff'}
TILES = [
    (3, 4, """
.dfe.
eabbc
.bad.
"""),
    (1, 4, """
..efef....
.ecefeec..
..ccb..ed.
"""),
    (2, 4, """
.d..fe..
.d.e..fc
dfe...ce
.e...de.
"""),
    (2, 5, """
e..dc..
...e..d
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 12, 12)


UPDATE = (
    "v.birth=2.35-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,7);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(.134+.093*v.j);"
    "v.d=1.92-.091*v.j;"
    "v.ang=45*v.j+332*v.t;"
    "v.rad=.291+.79*Math.clamp((v.t-1.56)/.46,0,1);"
    "v.x=-1.24+2.21*v.t/2.04+Math.cos(v.ang)*v.rad;"
    "v.y=1.14+.19*Math.sin(711*v.t)+Math.sin(v.ang)*v.rad;"
    "v.z=-0.418;"
    "v.turn=v.ang;"
    "v.frame=v.t<.49?0:(v.t<1.57?1+Math.mod(v.j+Math.floor(11*v.t),2):3);"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.13):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:ball_lightning",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/ball_lightning"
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
                    "0.375*v.size",
                    "0.375*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 12,
                    "texture_height": 48,
                    "uv": [
                        "v.flip<0?12:0",
                        "12*v.frame"
                    ],
                    "uv_size": [
                        "12*v.flip",
                        12
                    ]
                }
            }
        }
    }
}
