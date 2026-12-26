"""물속 잉크 확산 · 진한 먹물 한 방울이 수면 아래로 가라앉습니다. 가장자리가 갈라지며 물이 남보라색으로 물듭니다."""
from pixels import sprite, strip

TAGS = ['cloud']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.74}
SECONDS = 5.48
COLORS = {'k': '1b1430', 'a': '2c2251', 'b': '403576', 'c': '65589c', 'd': '8b89bf', 'e': '939dd5', 'f': 'c8d8f6'}
TILES = [
    (3, 3, """
.dd.
bca.
.aa.
"""),
    (2, 3, """
.dcb.
cbkka
.abkba
"""),
    (1, 3, """
..dcba.
.bbaabc
cbk.ba.
.aba..a
"""),
    (1, 3, """
..e.cd.
.db..cb
c...ab.
.ab....
"""),
    (1, 4, """
.d...b.
b.....c
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.62-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,9);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.086+.073*v.j);"
    "v.d=1.48+.16*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.spread=Math.clamp((v.u-.16)/.84,0,1);"
    "v.rad=.036+(.49+.38*v.r)*v.spread;"
    "v.x=v.rad*Math.cos(v.a);"
    "v.y=.87-.56*v.e+.269*v.spread*Math.sin(313*v.u+v.a);"
    "v.z=v.rad*Math.sin(v.a)+.17*v.spread;"
    "v.turn=v.a+53*v.spread;"
    "v.frame=(v.u<0.16?0:(v.u<0.34?1:(v.u<0.61?2:(v.u<0.84?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.79+.35*v.r):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:ink_diffusion",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/ink_diffusion"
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
                "max_lifetime": "2.62-v.emitter_age"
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
                    "texture_height": 50,
                    "uv": [
                        "v.flip<0?10:0",
                        "10*v.frame"
                    ],
                    "uv_size": [
                        "10*v.flip",
                        10
                    ]
                }
            },
            "minecraft:particle_appearance_lighting": {}
        }
    }
}
