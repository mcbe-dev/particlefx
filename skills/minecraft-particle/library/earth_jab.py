"""돌주먹 찍기 · 두꺼운 현무암 조각이 주먹 앞에 뭉쳐 한 번 뻗고 충돌과 동시에 좌우로 갈라집니다."""
from pixels import sprite, strip

TAGS = ['burst', 'structure']
PREVIEW = {'width': 4.8, 'height': 3.85, 'focus_z': 1.27, 'body': True, 'floor': 0, 'every': 1.65}
SECONDS = 3.3
COLORS = {'k': '212537', 'a': '424361', 'b': '657191', 'c': '92aed1', 'd': 'b8e3e4', 'e': 'e6fffa', 'f': 'ffffff', 'g': 'e98838', 'x': 'fac969'}
TILES = [
    (2, 3, """
.edc.
dcbaa
dcbaa
.ba..
"""),
    (1, 2, """
..edcc.
.eccbba
dcccbaa
cbbbbaa
.baaka.
..aaa..
"""),
    (2, 2, """
.eddc.
deccbb
dbggaa
cgxaba
.baaa.
"""),
    (2, 3, """
.dd...
ecg.a.
dgbaa.
a..ka.
"""),
    (3, 4, """
.c.b
b.a.
"""),
    (4, 4, """
a
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=1.51-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,6);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/11;"
    "v.ca=Math.cos(v.a);"
    "v.sa=Math.sin(v.a);"
    "v.time=v.t-(.37);"
    "v.d=0.84;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.l=1-v.u;"
    "v.drop=Math.max(0,2*v.u-1);"
    "v.radius=.17+.49*v.l*v.l+(.69+.26*v.q)*v.drop;"
    "v.x=v.ca*v.radius+.37*v.l;"
    "v.y=.99+v.sa*v.radius-.49*v.drop*v.drop;"
    "v.drive=Math.min(1,3.7*v.u*v.u);"
    "v.z=.7+1.63*v.drive+.2*v.q;"
    "v.turn=v.ca*(34+147*v.drop);"
    "v.frame=(v.u<0.18?0:(v.u<0.5?1:(v.u<0.6?2:(v.u<0.76?3:(v.u<0.91?4:5)))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.92+.26*v.q):0;"
    "v.reach=(.68-.23*v.drive);"
    "v.x=v.x*v.reach;"
    "v.y=1.68+(v.y-1.68)*v.reach;"
    "v.z=v.z*v.reach;"
    "v.size=v.size*v.reach;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:earth_jab",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/earth_jab"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.373
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 21
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.51-v.emitter_age"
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
                    "texture_height": 60,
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
