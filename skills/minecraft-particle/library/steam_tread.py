"""눈 위 뜨거운 발자국 · 달아오른 장화가 눈에 닿을 때 발뒤꿈치의 눈이 녹으며 낮은 흰 김이 뒤로 샙니다."""
from pixels import sprite, strip

TAGS = ['cloud']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.59}
SECONDS = 3.18
COLORS = {'k': '344058', 'a': '5d758e', 'b': '86a0ae', 'c': 'a2b9c4', 'd': 'ccdbe1', 'e': 'e8f5ff', 'f': 'ffffff', 'g': 'db6636', 'x': 'ffc656'}
TILES = [
    (3, 4, """
.xg.
gdab
"""),
    (2, 3, """
.dxdd.
deccd.
.dba.
"""),
    (1, 3, """
.effd..
ffdede
.ecccb
"""),
    (1, 3, """
..e.e..
fd...dc
.c..c..
"""),
    (2, 4, """
e....b
..d...
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=1.47-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,5);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.09+.073*v.j);"
    "v.d=.88+.11*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.hand*(.127+.27*v.r*v.e);"
    "v.y=.067+.46*v.u*v.u+.08*v.s;"
    "v.z=-.14-.58*v.e+.16*Math.sin(v.a);"
    "v.turn=v.hand*(15+43*v.u);"
    "v.frame=(v.u<0.09?0:(v.u<0.27?1:(v.u<0.51?2:(v.u<0.78?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.69+.21*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:steam_tread",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/steam_tread"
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
                "max_lifetime": "1.47-v.emitter_age"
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
                    "texture_height": 50,
                    "uv": [
                        "v.flip<0?10:0",
                        "10*v.frame"
                    ],
                    "uv_size": [
                        "10*v.flip",
                        10
                    ]
                }
            },
            "minecraft:particle_appearance_lighting": {}
        }
    }
}
