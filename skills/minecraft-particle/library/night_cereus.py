"""달빛 선인장 · 작은 가시밭에 하얀 꽃이 잇달아 피었다가 밤이 지나면 안으로 오므라듭니다."""
from pixels import sprite, strip

TAGS = ['glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 3.36}
SECONDS = 6.72
COLORS = {'k': '1b3026', 'a': '355223', 'b': '588326', 'c': '83ad31', 'd': 'abcf40', 'e': 'd8ed6c', 'f': 'f9ffa6', 'g': 'f0d9ef', 'x': 'fffbfc', 'y': 'fce477'}
TILES = [
    (3, 6, """
.cc.
dbbb
bbad
"""),
    (2, 5, """
..b..
.agba
dcbbb
bbabd
"""),
    (2, 4, """
..gg..
.gxgg.
.bcab.
dbbbcc
.aaba.
"""),
    (1, 3, """
x.g.g.x
.xyyyx.
.ggxgg.
..acb..
.dbbbb.
.baabb.
"""),
    (1, 5, """
.x...g.
..gc...
.cbbaa.
.aaaba.
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=3.24-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,5);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.11+.18*v.j);"
    "v.d=1.88+.16*v.r;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=(.35+.57*v.q)*Math.cos(v.a);"
    "v.y=.014+0.25*(1.01+.24*v.r);"
    "v.z=(.35+.57*v.q)*Math.sin(v.a);"
    "v.turn=0;"
    "v.frame=(v.u<0.12?0:(v.u<0.21?1:(v.u<0.35?2:(v.u<0.72?3:(v.u<0.82?2:(v.u<0.92?1:4))))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.01+.24*v.r):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:night_cereus",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/night_cereus"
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
                "max_lifetime": "3.24-v.emitter_age"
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
            }
        }
    }
}
