"""보석 면 따기 · 세공대 중앙의 원석을 돌아가며 두드리면 모서리마다 작은 파편이 떨어지고 다듬은 면이 차례로 반짝입니다."""
from pixels import sprite, strip

TAGS = ['burst', 'glow']
PREVIEW = {'width': 3.25, 'height': 3.15, 'focus_z': 0.0, 'body': False, 'floor': 0.76, 'every': 2.04}
SECONDS = 4.08
COLORS = {'a': '15514c', 'b': '1e8466', 'c': '23ba7d', 'd': '68ed99', 'e': 'd7ffaf', 'f': 'fffff6'}
TILES = [
    (1, 2, """
edc
cba
"""),
    (1, 1, """
.edc
edcb
.cba
"""),
    (1, 1, """
..e.
.efc
efcb
.ba.
"""),
    (1, 1, """
.f.
efe
.e.
"""),
    (1, 2, """
d..e
"""),
    (2, 2, """
b
"""),
    (2, 2, """
dc
ba
"""),
    (2, 2, """
c.
.b
"""),
    (2, 2, """
a
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 6, 6)


UPDATE = (
    "v.birth=1.9-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,9);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.097+.157*v.i+.076*Math.mod(v.j,2));"
    "v.d=v.hand==1?.84:.47;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.b=v.i*72;"
    "v.r=v.hand==1?.15:.15+.35*v.e;"
    "v.x=v.r*Math.sin(v.b);"
    "v.y=v.hand==1?.14:.134+.21*v.s-.07*v.u;"
    "v.z=v.r*Math.cos(v.b);"
    "v.turn=v.hand==1?0:164*v.u;"
    "v.frame=v.hand==1?(v.u<.12?0:v.u<.38?1:v.u<.47?2:v.u<.62?3:v.u<.79?4:5):v.u<.56?6:v.u<.88?7:8;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.77+.16*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:facet_chip",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/facet_chip"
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
                "max_lifetime": "1.9-v.emitter_age"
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
                    "0.1875*v.size",
                    "0.1875*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 6,
                    "texture_height": 54,
                    "uv": [
                        "v.flip<0?6:0",
                        "6*v.frame"
                    ],
                    "uv_size": [
                        "6*v.flip",
                        6
                    ]
                }
            }
        }
    }
}
