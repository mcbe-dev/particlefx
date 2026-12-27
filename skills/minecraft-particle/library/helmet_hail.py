"""투구의 우박 · 투구 꼭대기에 단단한 우박이 부딪힙니다. 납작하게 깨진 조각이 양옆으로 튀어 어깨를 지나갑니다."""
from pixels import sprite, strip

TAGS = ['burst']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.25}
SECONDS = 4.5
COLORS = {'k': '2d3e6a', 'a': '4764a3', 'b': '6d98c7', 'c': 'a3ccea', 'd': 'bfe9fa', 'e': 'e8f8fb', 'f': 'ffffff'}
TILES = [
    (2, 2, """
.fe.
dec.
.ca.
"""),
    (1, 3, """
.ffed.
dcba.
"""),
    (1, 3, """
f..ec
.c..b
"""),
    (2, 3, """
.fd
ec.
"""),
    (2, 3, """
d..b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.13-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,7);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.107+.124*v.j);"
    "v.d=.88+.11*v.r;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.fall=Math.min(1,v.u/.26);"
    "v.bounce=Math.clamp((v.u-.32)/.68,0,1);"
    "v.x=v.hand*(.111+.061*v.r+.52*v.bounce);"
    "v.y=1.891+.76*(1-v.fall*v.fall)+.169*Math.sin(180*v.bounce)-.81*v.bounce*v.bounce;"
    "v.z=.119*Math.cos(v.a)-.14*v.bounce;"
    "v.turn=v.hand*178*v.bounce;"
    "v.frame=(v.u<0.26?0:(v.u<0.36?1:(v.u<0.48?2:(v.u<0.76?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.68+.19*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:helmet_hail",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/helmet_hail"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.423
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 24
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.13-v.emitter_age"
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
