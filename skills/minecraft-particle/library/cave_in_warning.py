"""천장 낙진 · 머리 위에서 마른 흙이 가느다란 줄로 새다가 굵은 돌멩이가 한꺼번에 떨어집니다."""
from pixels import sprite, strip

TAGS = ['cloud']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.57}
SECONDS = 5.14
COLORS = {'k': '261e26', 'a': '513327', 'b': '8a502d', 'c': 'bb7141', 'd': 'df9e5b', 'e': 'ffd595', 'f': 'fff3ce'}
TILES = [
    (4, 4, """
c.
.b
"""),
    (4, 2, """
.c
b.
.b
..
a.
"""),
    (3, 3, """
.dc.
bcca
.baa
"""),
    (2, 4, """
.bdac.
cbacba
"""),
    (1, 4, """
..c..d.
b..bb..
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.45-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,15);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.09+.064*v.j);"
    "v.d=.93+.17*v.r;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.drop=Math.min(1,v.u/.78);"
    "v.x=1.09*Math.cos(v.a)*(.32+.68*v.q);"
    "v.y=.081+(1.99+.28*v.q)*(1-v.drop*v.drop);"
    "v.z=.75*Math.sin(v.a);"
    "v.turn=0;"
    "v.frame=v.u<.12?0:(v.u<.78?(v.j<8?1:2):(v.u<.88?3:4));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(.72+.42*v.r):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:cave_in_warning",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/cave_in_warning"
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
                "max_lifetime": "2.45-v.emitter_age"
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
