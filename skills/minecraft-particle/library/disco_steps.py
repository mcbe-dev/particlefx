"""디스코 스텝 · 발밑에 서로 어긋난 세 쌍의 발광 타일이 왼발과 오른발 순서로 켜졌다가 마지막에 함께 하얗게 번쩍입니다."""
from pixels import sprite, strip

TAGS = ['glow', 'trail']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.253}
SECONDS = 4.506
COLORS = {'a': '4d3069', 'b': '814ea2', 'c': 'b068d5', 'd': 'df99f0', 'e': 'ffcdee', 'f': 'fff9f8', 'g': 'f578a1', 'x': '71eec4'}
TILES = [
    (2, 2, """
aba
bcb
aba
"""),
    (1, 2, """
cdddc
dgggd
dgggd
cdddc
"""),
    (1, 2, """
beeeb
exxxe
exxxe
beeeb
"""),
    (1, 2, """
.eee.
efffe
efffe
.eee.
"""),
    (1, 2, """
e...e
..c..
d...d
"""),
    (2, 3, """
c.b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.113-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,5);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.time=v.t-(0.309);"
    "v.d=1.612;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=v.hand*(v.i==1?.39:.197);"
    "v.y=0.021;"
    "v.z=.381*(v.i-1);"
    "v.turn=0-(v.yaw??0);"
    "v.frame=v.t>1.3&&v.t<1.58?3:v.t>1.58?(v.u<.92?4:5):v.t<.423+.14*v.j?0:v.t<.683+.14*v.j?1+Math.mod(v.j,2):0;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.182):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:disco_steps",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/disco_steps"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.323
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 18
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.113-v.emitter_age"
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
                    "texture_height": 48,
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
            }
        }
    }
}
