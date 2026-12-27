"""솟는 샘물 · 양손을 내리자 발앞에서 갈라진 물줄기가 앞사람 양옆에서 샘처럼 솟으며 연둣빛으로 바뀝니다."""
from pixels import sprite, strip

TAGS = ['glow', 'trail']
PREVIEW = {'width': 5.31, 'height': 3.85, 'focus_z': 1.52, 'body': True, 'floor': 0, 'every': 2.09}
SECONDS = 4.18
COLORS = {'k': '182644', 'a': '285078', 'b': '287ea7', 'c': '27bed0', 'd': '72eef1', 'e': 'c5fbfc', 'f': 'f8ffff', 'g': '39bc7a', 'x': 'a2fb8d', 'y': 'eeffcb'}
TILES = [
    (1, 3, """
.eed.
dccba
"""),
    (1, 3, """
.fedd.
edcbaa
"""),
    (1, 3, """
.yxx.
xggba
"""),
    (1, 3, """
.x..g
g..a.
"""),
    (3, 3, """
g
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
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,13);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.time=v.t-(.13+.107*v.i);"
    "v.d=0.87;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.down=Math.min(1,3*v.u);"
    "v.lift=Math.max(0,(v.u-.33)/.67);"
    "v.x=v.hand*(.31+.49*v.s);"
    "v.y=1.07-.89*v.down+1.31*v.lift;"
    "v.z=1.17+1.81*v.e;"
    "v.turn=v.hand*(71-137*v.u);"
    "v.frame=(v.u<0.16?0:(v.u<0.36?1:(v.u<0.57?2:(v.u<0.78?3:4))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.19-.15*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:spring_rise",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/spring_rise"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.723
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 42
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
            }
        }
    }
}
