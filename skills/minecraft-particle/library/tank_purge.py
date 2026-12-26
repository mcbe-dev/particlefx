"""잠수통 압력 배출 · 등 뒤 밸브에서 굵은 공기방울이 두 차례 터집니다. 작은 기포들이 양쪽 어깨 뒤로 갈라져 올라갑니다."""
from pixels import sprite, strip

TAGS = ['burst']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.51}
SECONDS = 5.02
COLORS = {'k': '173240', 'a': '175866', 'b': '218e8d', 'c': '32b391', 'd': '6fdcaa', 'e': 'c1f9ce', 'f': 'f7ffe4'}
TILES = [
    (1, 3, """
.eed.
dccc.
"""),
    (1, 2, """
.efde.
e..cd.
b...d.
.bbc..
"""),
    (2, 2, """
.fe.
d..b
.bc.
"""),
    (1, 3, """
d..e.
.b..c
"""),
    (2, 3, """
e..c
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.39-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,9);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.09+.061*v.j+.31*Math.floor(v.j/5));"
    "v.d=1.09+.12*v.r;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.hand*(.084+(.34+.31*v.q)*v.e);"
    "v.y=1.24+.09*v.s+(1.01+.29*v.r)*v.u*v.u;"
    "v.z=-.259-.318*v.e+.109*Math.cos(v.a)*v.u;"
    "v.turn=0;"
    "v.frame=(v.u<0.09?0:(v.u<0.37?1:(v.u<0.72?2:(v.u<0.9?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.81+.28*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:tank_purge",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/tank_purge"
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
                "max_lifetime": "2.39-v.emitter_age"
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
