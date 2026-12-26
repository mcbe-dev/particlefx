"""덩굴 절단 · 늘어진 덩굴 세 가닥이 중간부터 끊어져 꼬인 끝이 아래로 풀려 떨어집니다."""
from pixels import sprite, strip

TAGS = ['burst']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.09}
SECONDS = 4.18
COLORS = {'k': '1b3026', 'a': '355223', 'b': '588326', 'c': '83ad31', 'd': 'abcf40', 'e': 'd8ed6c', 'f': 'f9ffa6'}
TILES = [
    (2, 1, """
.d.
.c.
cba
.ba
.a.
"""),
    (2, 1, """
.c.
.b.
cb.
.aa
.ba
.a.
"""),
    (2, 1, """
.c.
.b.
...
..a
.ba
.a.
"""),
    (2, 2, """
c..b
.ba.
..ac
.a..
"""),
    (1, 3, """
d....
..b.a
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.97-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,11);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.a=137.51*v.j;"
    "v.time=v.t-(.1+.061*v.j);"
    "v.d=1.22+.61-.061*v.j;"
    "v.fall=Math.clamp((v.t-1)/.83,0,1);"
    "v.x=-.41+.41*Math.mod(v.j,3)+.27*Math.sin(v.a)*v.fall;"
    "v.y=.138+(1.46-.27*Math.floor(v.j/3))*(1-v.fall*v.fall);"
    "v.z=.11*Math.cos(v.a)+.37*v.fall;"
    "v.turn=v.hand*81*v.fall;"
    "v.frame=v.t<.85?1:(v.t<1.03?2:(v.t<1.39?0:(v.t<1.71?3:4)));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.06):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:liana_cut",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/liana_cut"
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
                "max_lifetime": "1.97-v.emitter_age"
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
            },
            "minecraft:particle_appearance_lighting": {}
        }
    }
}
