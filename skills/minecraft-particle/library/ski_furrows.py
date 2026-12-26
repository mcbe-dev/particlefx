"""스키 활강 자국 · 두 줄의 긴 홈이 눈 위에 나란히 패이고 바깥에 남은 눈 가장자리가 메워집니다."""
from pixels import sprite, strip

TAGS = ['trail']
PREVIEW = {'width': 4.4, 'height': 3.85, 'focus_z': 1.06, 'body': True, 'floor': 0, 'every': 2.52}
SECONDS = 5.04
COLORS = {'k': '263456', 'a': '47668b', 'b': '7598bb', 'c': '99bfdc', 'd': 'b9def2', 'e': 'e3f6ff', 'f': 'ffffff'}
TILES = [
    (2, 2, """
.c.
.b.
.b.
"""),
    (2, 1, """
fcab
edab
fcab
.da.
.ba.
"""),
    (2, 1, """
fdaa
edba
ddab
ecca
dcaa
edba
"""),
    (2, 1, """
dfc.
.dd.
.cb.
dc..
ea..
"""),
    (2, 2, """
..d.
.c..
..e.
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.4-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,11);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.time=v.t-(.1+.121*v.i);"
    "v.d=1.39;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=v.hand*(.24+.036*Math.cos(v.i*63));"
    "v.y=0.021;"
    "v.z=.49+.34*v.i;"
    "v.turn=90-v.h;"
    "v.frame=(v.u<0.08?0:(v.u<0.21?1:(v.u<0.63?2:(v.u<0.86?3:4))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:ski_furrows",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/ski_furrows"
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
                "max_lifetime": "2.4-v.emitter_age"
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
                "facing_camera_mode": "direction_z",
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
                },
                "direction": {
                    "mode": "custom",
                    "custom_direction": [
                        0,
                        -1,
                        0
                    ]
                }
            },
            "minecraft:particle_appearance_lighting": {}
        }
    }
}
