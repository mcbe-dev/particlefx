"""지하수 신호 · 모래 속에서 일렁이는 푸른 물빛이 세 군데서 좁혀져 한 지점에 물방울로 솟습니다."""
from pixels import sprite, strip

TAGS = ['glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.48}
SECONDS = 4.96
COLORS = {'k': '172f58', 'a': '216298', 'b': '308ec2', 'c': '51c1df', 'd': '8ae4f0', 'e': 'bff8fa', 'f': 'f3ffff'}
TILES = [
    (1, 3, """
.cdcc.
abbba.
"""),
    (1, 3, """
.deed.
.dbb.
"""),
    (2, 2, """
.eb.
ecd
.bb.
"""),
    (1, 2, """
..e..
.fed.
deedc
.cba.
"""),
    (1, 3, """
.e..c
..d..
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
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,3);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(v.j==0?1.04:.13+.071*v.j);"
    "v.d=v.j==0?1.08:.91-.071*v.j;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.j==0?0:1.07*Math.cos(120*v.j)*(1-v.e);"
    "v.y=v.j==0?.119+.67*v.s:.081;"
    "v.z=v.j==0?0:1.07*Math.sin(120*v.j)*(1-v.e);"
    "v.turn=0;"
    "v.frame=v.j==0?(v.u<.14?2:(v.u<.78?3:4)):(v.u<.57?0:1);"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(v.j==0?1.2:.93):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:water_table",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/water_table"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.223
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 12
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
            }
        }
    }
}
