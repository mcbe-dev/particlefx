"""흐르는 용암 망토 · 용암 지대를 벗어날 때 등에 두껍게 붙은 불길이 옆으로 펼쳐집니다. 끝단이 검은 돌로 굳어 한 조각씩 떨어집니다."""
from pixels import sprite, strip

TAGS = ['drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.823}
SECONDS = 5.646
COLORS = {'k': '35192a', 'a': '75202b', 'b': 'b03826', 'c': 'dc5423', 'd': 'f99c20', 'e': 'ffe064', 'f': 'fff6bb', 'g': '383240', 'x': '554752'}
TILES = [
    (1, 2, """
.ed..ec
ceffedc
edddcbd
ccdaabc
.cddbc.
"""),
    (1, 2, """
..de.ce
ededded
ddccabc
.cbbccb
ggaacga
"""),
    (1, 3, """
.ecxgg.
xxagxac
.gggxxc
..cgaag
"""),
    (1, 3, """
.xg..g.
x..gxag
.ac..g.
"""),
    (1, 4, """
g..x..b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.703-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,15);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.a=137.51*v.j;"
    "v.time=v.t-(.121+.119*v.i);"
    "v.d=2.28-.086*v.i;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.spread=Math.clamp((v.u-0)/.394,0,1);"
    "v.drop=Math.clamp((v.u-.627)/.358,0,1);"
    "v.x=v.hand*(.247+.141*v.i*v.spread+.119*Math.sin(253*v.u));"
    "v.y=1.383-.102*v.i-.925*v.drop*(1-.104*v.i);"
    "v.z=-.271-.341*v.spread-.153*Math.sin(v.a);"
    "v.turn=v.hand*(11+24*v.spread+71*v.drop);"
    "v.frame=(v.u<0.218?0:(v.u<0.469?1:(v.u<0.652?2:(v.u<0.846?3:4))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.476-.018*v.i):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:lava_mantle",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/lava_mantle"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.823
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 48
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.703-v.emitter_age"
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
