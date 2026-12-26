"""꽃가루 털기 · 낮게 핀 꽃을 지나며 다리에 묻은 꽃가루가 한꺼번에 떨어져 뒤로 퍼집니다."""
from pixels import sprite, strip

TAGS = ['cloud']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.95}
SECONDS = 3.9
COLORS = {'k': '2a1d24', 'a': '543322', 'b': '835428', 'c': 'b7833e', 'd': 'e1b54d', 'e': 'f8dd86', 'f': 'fffad2'}
TILES = [
    (2, 2, """
.ed.
deb.
.bc.
"""),
    (1, 2, """
.fd..
.ecd.
dbc.b
"""),
    (1, 2, """
e..d.
..cc.
b..c.
"""),
    (1, 3, """
.e...
...c.
"""),
    (3, 3, """
d.
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.83-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,11);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.08+.051*v.j);"
    "v.d=1.51-.051*v.j;"
    "v.fly=Math.clamp((v.t-.68)/.91,0,1);"
    "v.x=v.hand*(.269+.041*v.q+v.fly*(.43+.36*v.r));"
    "v.y=.087+(.22+.43*v.r)*(1-v.fly)+.21*Math.sin(v.fly*180);"
    "v.z=.19*Math.cos(v.a)-(.21+.57*v.q)*v.fly;"
    "v.turn=v.hand*110*v.fly;"
    "v.frame=v.t<.68?0:(v.fly<.26?1:(v.fly<.62?2:(v.fly<.86?3:4)));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.68+.23*v.r):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:pollen_coat",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/pollen_coat"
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
                "max_lifetime": "1.83-v.emitter_age"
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
