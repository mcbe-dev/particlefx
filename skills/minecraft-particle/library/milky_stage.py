"""은하수 퇴장 · 양팔 아래에서 퍼진 별무리가 위로 감기며 무대 뒤편에 은하수 같은 띠를 만들고 끝에서부터 사라집니다."""
from pixels import sprite, strip

TAGS = ['trail', 'magic']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.347}
SECONDS = 4.694
COLORS = {'b': '814ea2', 'c': 'b068d5', 'd': 'df99f0', 'e': 'ffcdee', 'f': 'fff9f8', 'g': '62bbfb', 'x': 'c7ecff'}
TILES = [
    (4, 5, """
.gd.
cb.c
"""),
    (3, 4, """
.x..e.
ggedcc
c..b.x
"""),
    (1, 3, """
.e..gx..d
.d...e..g
ddggxfgee
g.b..e.c.
..d..x...
"""),
    (2, 4, """
.g...b..
...ged.e
e.g..c..
"""),
    (3, 5, """
g...d
.b...
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 12, 12)


UPDATE = (
    "v.birth=2.207-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,13);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.117+.136*v.i);"
    "v.d=1.056;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.x=v.hand*(.426+.561*Math.sin(174*v.u)-.487*v.u*v.u);"
    "v.y=.873+1.172*v.u+.219*Math.sin(v.i*83);"
    "v.z=.247-.609*v.e;"
    "v.turn=v.hand*(33-111*v.u);"
    "v.frame=(v.u<0.14?0:(v.u<0.28?1:(v.u<0.53?2:(v.u<0.78?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.879+.263*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:milky_stage",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/milky_stage"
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
                "max_lifetime": "2.207-v.emitter_age"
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
                    "0.375*v.size",
                    "0.375*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 12,
                    "texture_height": 60,
                    "uv": [
                        "v.flip<0?12:0",
                        "12*v.frame"
                    ],
                    "uv_size": [
                        "12*v.flip",
                        12
                    ]
                }
            }
        }
    }
}
