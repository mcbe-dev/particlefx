"""암석 천공 · 한 점에서 회전하며 잘려 나온 암석 부스러기가 옆으로 튀어나와 바닥을 구릅니다."""
from pixels import sprite, strip

TAGS = ['burst']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.01}
SECONDS = 4.02
COLORS = {'k': '22222f', 'a': '3c4055', 'b': '595d75', 'c': '7c8298', 'd': 'a4acc0', 'e': 'c8d2e1', 'f': 'f3f8fe'}
TILES = [
    (1, 1, """
.de.
dbc.
.ak.
"""),
    (1, 1, """
.cd.
.ac.
.ab.
"""),
    (1, 1, """
..d.
.acb
..a.
"""),
    (1, 2, """
.c.
ba.
"""),
    (1, 2, """
a..c
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 6, 6)


UPDATE = (
    "v.birth=1.89-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,14);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.08+.061*v.j);"
    "v.d=.56+.16*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.arc=4*v.u*(1-v.u);"
    "v.rad=.08+(.46+.49*v.r)*v.u;"
    "v.ang=v.a+182*Math.min(1,2.5*v.u);"
    "v.x=v.rad*Math.cos(v.ang);"
    "v.y=.057+(.19+.38*v.q)*v.arc+.11*Math.max(0,Math.sin((v.u-.77)*782))*Math.max(0,v.u*4-3);"
    "v.z=v.rad*Math.sin(v.ang);"
    "v.turn=v.a+283*v.e;"
    "v.frame=(v.u<0.19?0:(v.u<0.37?1:(v.u<0.58?2:(v.u<0.89?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.76+.29*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:drill_tailings",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/drill_tailings"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.773
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 45
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.89-v.emitter_age"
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
                    "texture_height": 30,
                    "uv": [
                        "v.flip<0?6:0",
                        "6*v.frame"
                    ],
                    "uv_size": [
                        "6*v.flip",
                        6
                    ]
                }
            },
            "minecraft:particle_appearance_lighting": {}
        }
    }
}
