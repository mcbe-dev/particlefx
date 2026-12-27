"""접지판 방전 · 양쪽 팔을 따라 흐르던 전기가 발밑 접지판으로 흘러내립니다. 발치에 닿은 전류는 두 방향으로 튀어나가 꺼집니다."""
from pixels import sprite, strip

TAGS = ['glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.33}
SECONDS = 4.66
COLORS = {'k': '173240', 'a': '175866', 'b': '218e8d', 'c': '32b391', 'd': '6fdcaa', 'e': 'c1f9ce', 'f': 'f7ffe4'}
TILES = [
    (2, 2, """
.fe.
de.
.d.
"""),
    (2, 2, """
.ef.
.d..
..fe
.d..
"""),
    (2, 2, """
d.fd
.ec.
.c..
"""),
    (1, 3, """
.dfec
e...d
"""),
    (2, 3, """
c..b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.21-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,9);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.113+.117*v.i);"
    "v.d=1.197+.1*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.down=Math.min(1,v.u/.61);"
    "v.discharge=Math.clamp((v.u-.61)/.39,0,1);"
    "v.x=v.hand*(.436-.194*v.down+.69*v.discharge);"
    "v.y=.089+1.21*(1-v.down)+.121*Math.sin(180*v.discharge);"
    "v.z=.161*Math.cos(v.a)+.149*v.discharge;"
    "v.turn=0;"
    "v.frame=v.u<.086?0:(v.u<.61?1+Math.mod(Math.floor(17*v.u),2):(v.u<.84?3:4));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.82):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:degauss_pad",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/degauss_pad"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.523
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 30
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.21-v.emitter_age"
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
