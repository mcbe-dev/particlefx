"""모닥불 소화 · 남아 있던 숯불이 바깥부터 검어지고 꺼진 자리에서 짧은 수증기가 올라옵니다."""
from pixels import sprite, strip

TAGS = ['cloud']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.07}
SECONDS = 4.14
COLORS = {'k': '35192a', 'a': '75202b', 'b': 'b03826', 'c': 'dc5423', 'd': 'f99c20', 'e': 'ffe064', 'f': 'fff6bb', 'g': '494853', 'x': '898992', 'y': 'd6d5cf'}
TILES = [
    (1, 2, """
.edd.
dcbc.
abaaa
"""),
    (1, 2, """
.cbca
cbbgy
agggg
"""),
    (1, 2, """
.bgg.
ggggg
akkka
"""),
    (1, 2, """
.xyy.
yxxyx
..ggg
"""),
    (1, 2, """
.yy..
yx.y.
x..x.
"""),
    (1, 3, """
.y..x
..x..
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.95-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,8);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.08+.074*v.j);"
    "v.d=1.04+.12*v.r;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.steam=Math.clamp((v.u-.38)/.62,0,1);"
    "v.x=.42*Math.cos(v.a)+.19*v.steam*Math.sin(v.a);"
    "v.y=.089+(.8+.53*v.q)*v.steam;"
    "v.z=.31*Math.sin(v.a)+.15*v.steam;"
    "v.turn=v.hand*61*v.steam;"
    "v.frame=(v.u<0.14?0:(v.u<0.29?1:(v.u<0.39?2:(v.u<0.55?3:(v.u<0.76?4:5)))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:douse_coals",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/douse_coals"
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
                "max_lifetime": "1.95-v.emitter_age"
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
