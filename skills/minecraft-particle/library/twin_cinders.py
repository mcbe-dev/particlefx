"""불씨 맞교환 · 왼쪽 불씨가 낮게 가로지르고 오른쪽에서 뛰어오른 불씨가 같은 자리로 내리꽂힙니다."""
from pixels import sprite, strip

TAGS = ['trail', 'glow']
PREVIEW = {'width': 5.11, 'height': 3.85, 'focus_z': 1.42, 'body': True, 'floor': 0, 'every': 1.99}
SECONDS = 3.98
COLORS = {'k': '34243c', 'a': '77304a', 'b': 'c14040', 'c': 'ff7337', 'd': 'ffb833', 'e': 'fff195', 'f': 'fffff7'}
TILES = [
    (1, 2, """
..de.
.dcb.
cba..
"""),
    (1, 2, """
...ef.
.edddc
dcbba.
ba....
"""),
    (1, 2, """
..ff..
.efed.
edddca
.cba..
"""),
    (1, 3, """
.de.c.
cc..b.
"""),
    (2, 3, """
b..c
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.85-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,11);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.time=v.t-(.11+.121*v.i);"
    "v.d=0.81;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.hand*(.83-.88*v.u);"
    "v.y=v.hand>0?.67+.98*v.s-.39*v.u:.29+.13*v.s;"
    "v.z=.76+2.11*v.u;"
    "v.turn=v.hand*(76-135*v.u);"
    "v.frame=(v.u<0.14?0:(v.u<0.67?1:(v.u<0.81?2:(v.u<0.92?3:4))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.28-.125*v.i):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:twin_cinders",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/twin_cinders"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.623
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 36
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.85-v.emitter_age"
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
