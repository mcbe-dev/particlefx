"""우레 같은 박수 · 공연자 양옆에서 연속으로 터지는 굵은 박수 파장이 서로 다른 높이에서 마지막 한 박자에 맞춰 크게 퍼집니다."""
from pixels import sprite, strip

TAGS = ['burst', 'trail']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.211}
SECONDS = 4.422
COLORS = {'b': 'b5651c', 'c': 'e69b23', 'd': 'ffd85b', 'e': 'fff6be'}
TILES = [
    (3, 4, """
.ddc
c...
"""),
    (2, 3, """
..ed.
.dc..
cb...
..b..
"""),
    (1, 2, """
d..ee..
.d.....
.c.ee..
d.c...b
b.....b
"""),
    (1, 2, """
...ee...
.ed...d.
dc......
c...ed..
b..d..c.
...b..b.
"""),
    (1, 3, """
.d.....e
c..c...
..b....b
"""),
    (2, 4, """
d....b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.071-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,9);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.116+.257*v.i);"
    "v.d=0.673;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.hand*(.681+.642*v.e);"
    "v.y=1.207+.327*Math.sin(81*v.i)+.159*v.s;"
    "v.z=-.117+.357*v.q;"
    "v.turn=v.hand*(39-61*v.e);"
    "v.frame=(v.u<0.12?0:(v.u<0.21?1:(v.u<0.37?2:(v.u<0.59?3:(v.u<0.81?4:5)))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(v.i==4?1.354:.861):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:clap_thunder",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/clap_thunder"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.523
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 30
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.071-v.emitter_age"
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
