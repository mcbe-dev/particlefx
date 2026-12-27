"""색가루 충돌 · 양편에서 던진 파란 가루와 붉은 가루가 가운데서 만나 보랏빛으로 변하며 위로 크게 피어납니다."""
from pixels import sprite, strip

TAGS = ['cloud', 'burst']
PREVIEW = {'width': 3.25, 'height': 3.15, 'focus_z': 0.0, 'body': False, 'floor': 0.76, 'every': 2.02}
SECONDS = 4.04
COLORS = {'a': '4d3069', 'b': '814ea2', 'c': 'b068d5', 'd': 'df99f0', 'e': 'ffcdee', 'g': 'dd3356', 'x': 'ff8b82', 'y': '207ba9', 'z': '73d8e7'}
TILES = [
    (4, 4, """
xg
gg
"""),
    (2, 3, """
.xxg.
xggbg
.gbb.
"""),
    (4, 4, """
zy
yy
"""),
    (2, 3, """
.zzy.
zyyby
.ybb.
"""),
    (3, 3, """
eedc
dccb
bbaa
"""),
    (1, 3, """
..eed..
eedcdcb
dc..ccb
.bbba..
"""),
    (2, 3, """
e..d.
.c..b
..b..
"""),
    (4, 4, """
d
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=1.88-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,11);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.103+.105*v.i);"
    "v.d=0.99;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.r=Math.max(0,1-v.u/.41);"
    "v.b=Math.clamp((v.u-.41)/.59,0,1);"
    "v.x=v.hand*(1.14*v.r+.49*v.b*Math.sin(v.a));"
    "v.y=.14*v.s+.71*v.b+.23*v.q;"
    "v.z=.24*v.q*Math.cos(v.a)+.32*v.b*Math.cos(v.a);"
    "v.turn=v.a+74*v.u;"
    "v.frame=v.u<.17?(v.hand==1?0:2):v.u<.41?(v.hand==1?1:3):v.u<.57?4:v.u<.74?5:v.u<.88?6:7;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.88+.32*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:pigment_clash",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/pigment_clash"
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
                "max_lifetime": "1.88-v.emitter_age"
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
                    "texture_height": 80,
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
