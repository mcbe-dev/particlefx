"""박하 짓이기기 · 초록 잎이 접혀 터지면서 위로 말리는 연한 박하 향이 두 갈래로 피어납니다."""
from pixels import sprite, strip

TAGS = ['cloud']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.41}
SECONDS = 4.82
COLORS = {'k': '173240', 'a': '175866', 'b': '218e8d', 'c': '32b391', 'd': '6fdcaa', 'e': 'c1f9ce', 'f': 'f7ffe4'}
TILES = [
    (1, 2, """
..dd.
.cebc
ccba.
ba...
"""),
    (1, 3, """
.dbdc.
cbbba.
"""),
    (1, 3, """
.ecd.
.cba.
"""),
    (1, 2, """
.efed
dc..d
.bc..
"""),
    (2, 2, """
.ef.
d..c
..d.
"""),
    (2, 3, """
d..c
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.29-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,6);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.a=137.51*v.j;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.12+.09*v.j);"
    "v.d=1.24+.13*v.r;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.rise=Math.clamp((v.u-.25)/.75,0,1);"
    "v.x=v.hand*(.09+.42*v.rise+.19*v.rise*Math.sin(561*v.u));"
    "v.y=.085+1.22*v.rise;"
    "v.z=.16*Math.cos(v.a)+.18*v.rise;"
    "v.turn=v.hand*(14-73*v.u);"
    "v.frame=(v.u<0.12?0:(v.u<0.23?1:(v.u<0.31?2:(v.u<0.58?3:(v.u<0.84?4:5)))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:mint_bruise",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/mint_bruise"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.373
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 21
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.29-v.emitter_age"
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
