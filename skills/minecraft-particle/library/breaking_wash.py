"""파도 손뼉 · 두 손을 모으며 생긴 물보라가 가운데서 한 번 높이 솟고 부서진 끝만 앞으로 멀리 뻗습니다."""
from pixels import sprite, strip

TAGS = ['trail', 'burst']
PREVIEW = {'width': 4.99, 'height': 3.85, 'focus_z': 1.36, 'body': True, 'floor': 0, 'every': 1.94}
SECONDS = 3.88
COLORS = {'k': '182644', 'a': '285078', 'b': '287ea7', 'c': '27bed0', 'd': '72eef1', 'e': 'c5fbfc', 'f': 'f8ffff'}
TILES = [
    (3, 4, """
.ec.
dca.
"""),
    (2, 3, """
..ee.
.efdc
dccba
"""),
    (2, 3, """
.efe.
effdc
dcebb
.cba.
"""),
    (1, 3, """
..e..d.
ed..ec.
c....b.
"""),
    (2, 4, """
.d...c
"""),
    (4, 4, """
c
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=1.8-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,11);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.time=v.t-(.12+.109*v.i);"
    "v.d=0.77;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.bind=Math.min(1,2.9*v.u);"
    "v.fling=Math.max(0,(v.u-.34)/.66);"
    "v.x=v.hand*(.47-.43*v.bind+.42*v.fling*v.q);"
    "v.y=1.13+.38*Math.sin(v.fling*180)*v.q-.38*v.fling*v.fling;"
    "v.z=1.03+.21*v.bind+1.56*v.fling;"
    "v.turn=v.hand*(41-78*v.u);"
    "v.frame=(v.u<0.14?0:(v.u<0.36?1:(v.u<0.53?2:(v.u<0.76?3:(v.u<0.92?4:5)))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.13-.2*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:breaking_wash",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/breaking_wash"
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
                "max_lifetime": "1.8-v.emitter_age"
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
            }
        }
    }
}
