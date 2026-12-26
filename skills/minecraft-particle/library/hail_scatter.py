"""우박 소나기 · 우박이 사선으로 떨어져 땅에 부딪히고 두 번 통통 튄 뒤 작은 얼음 알갱이로 깨집니다."""
from pixels import sprite, strip

TAGS = ['burst', 'drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.76}
SECONDS = 5.52
COLORS = {'k': '223459', 'a': '3c6195', 'b': '6a9dce', 'c': '91c7f3', 'd': 'c3e8f9', 'e': 'f4ffff'}
TILES = [
    (3, 2, """
.b
cc
de
"""),
    (2, 2, """
..c.
.ed.
dec.
.ba.
"""),
    (2, 2, """
.ed.
eedd
ddcb
.ba.
"""),
    (1, 3, """
.edec.
.cbaa.
"""),
    (1, 2, """
..e..d
.d..c.
b...a.
"""),
    (1, 3, """
.d...
....b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.64-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,18);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.08+.068*v.j);"
    "v.d=1.01+.17*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.fall=Math.min(1,v.u/.42);"
    "v.kick=v.u<.42?0:(v.u<.7?(.34+.16*v.q)*Math.sin((v.u-.42)*642.857):.134*Math.max(0,Math.sin((v.u-.7)*1040)));"
    "v.x=-1.32+2.34*v.r+.41*v.u;"
    "v.y=.072+(1.95+.57*v.r)*(1-v.fall*v.fall)+v.kick;"
    "v.z=.98*Math.sin(v.a)+.37*v.u;"
    "v.turn=v.u<.42?0:v.hand*415*v.kick;"
    "v.frame=(v.u<0.09?0:(v.u<0.37?1:(v.u<0.43?2:(v.u<0.46?3:(v.u<0.85?2:(v.u<0.93?4:5))))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.68+.22*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:hail_scatter",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/hail_scatter"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.973
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 57
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.64-v.emitter_age"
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
