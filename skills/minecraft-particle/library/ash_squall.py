"""잿빛 돌풍 · 타다 남은 불티가 바람에 휘날리며 회색 재로 식어 땅에 쌓입니다."""
from pixels import sprite, strip

TAGS = ['cloud', 'drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 3.05}
SECONDS = 6.1
COLORS = {'k': '22222f', 'a': '3c4055', 'b': '595d75', 'c': '7c8298', 'd': 'a4acc0', 'e': 'c8d2e1', 'f': 'f3f8fe', 'g': 'c1391f', 'x': 'ff8e26'}
TILES = [
    (2, 2, """
.gx.
gxb.
.a..
"""),
    (2, 2, """
.ag.
bac.
.ka.
"""),
    (2, 2, """
.dc.
bca.
.ba.
"""),
    (2, 2, """
.d.
.c.
b..
"""),
    (1, 3, """
.bca.
"""),
    (2, 3, """
c..a
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.j=v.particle_random_1*20;"
    "v.t=v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.94*v.particle_random_2);"
    "v.d=1.35+.57*v.particle_random_3;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=-1.6+2.4*v.e+.32*Math.sin(v.a+520*v.u);"
    "v.y=.05+(1.69+.94*v.r)*Math.max(0,1-v.u*1.29)+.18*v.s*Math.sin(520*v.u+v.a)*Math.max(0,1-v.u*1.29);"
    "v.z=1.27*Math.cos(v.a)+.24*v.u;"
    "v.turn=v.u<.77?300*v.u+v.a:0;"
    "v.frame=(v.u<0.14?0:(v.u<0.27?1:(v.u<0.46?2:(v.u<0.77?3:(v.u<0.92?4:5)))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.73+.39*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:ash_squall",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/ash_squall"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.05
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 22
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": 2.93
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
                    "texture_height": 48,
                    "uv": [
                        "v.flip<0?8:0",
                        "8*v.frame"
                    ],
                    "uv_size": [
                        "8*v.flip",
                        8
                    ]
                }
            },
            "minecraft:particle_appearance_lighting": {}
        }
    }
}
