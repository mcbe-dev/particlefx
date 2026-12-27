"""시든 풀 회복 · 갈색으로 축 처진 잎에 아래서부터 초록빛이 돌아오고 구부러진 줄기가 꼿꼿이 섭니다."""
from pixels import sprite, strip

TAGS = ['structure']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 3.18}
SECONDS = 6.36
COLORS = {'k': '1b3026', 'a': '355223', 'b': '588326', 'c': '83ad31', 'd': 'abcf40', 'e': 'd8ed6c', 'f': 'f9ffa6', 'g': '865129', 'x': 'c98435', 'y': 'e7b150'}
TILES = [
    (2, 6, """
.xgg.
g..gx
..gx.
"""),
    (2, 6, """
.xggg.
g..ggx
..ab..
"""),
    (2, 5, """
.xxbg.
.cb..g
c.aa..
..ba..
"""),
    (1, 5, """
.e...d.
.cc.db.
b..bb..
.baa...
"""),
    (1, 5, """
..ee..d.
..c..dc.
c..bad..
.b.ab...
"""),
    (2, 7, """
.c..d.
..ba..
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=3.06-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,8);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.12+.117*v.j);"
    "v.d=1.76+.14*v.r;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=.94*Math.cos(v.a);"
    "v.y=.014+0.25*(1.03+.43*v.q);"
    "v.z=.89*Math.sin(v.a);"
    "v.turn=0;"
    "v.frame=(v.u<0.15?0:(v.u<0.27?1:(v.u<0.39?2:(v.u<0.52?3:(v.u<0.87?4:5)))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.03+.43*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:wilt_reversal",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/wilt_reversal"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.473
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 27
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "3.06-v.emitter_age"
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
            },
            "minecraft:particle_appearance_lighting": {}
        }
    }
}
