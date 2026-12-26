"""정수 회수 · 바닥에서 한 번 튄 연두빛 정수들이 곡선을 그리며 몸 안으로 빨려 들어갑니다."""
from pixels import sprite, strip

TAGS = ['trail', 'glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.04}
SECONDS = 4.08
COLORS = {'k': '184b31', 'a': '327140', 'b': '59ad3e', 'c': '8cc838', 'd': 'c5ee4f', 'e': 'f5ff86', 'f': 'ffffe1'}
TILES = [
    (2, 2, """
.e.
dfd
.b.
"""),
    (1, 1, """
..cc..
.dfec.
cfedba
ceccba
.bbaa.
..aa..
"""),
    (1, 1, """
..dd..
.efed.
dfedcb
ddccba
.bbba.
..aa..
"""),
    (2, 2, """
.ed.
efd.
ddb.
.a..
"""),
    (2, 2, """
.f.
efe
.d.
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.9-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,8);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.075+.079*v.j);"
    "v.d=.90+.14*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.pull=Math.max(0,(v.u-.34)/.66);"
    "v.r=(.94+.73*v.q)*(1-v.pull*v.pull);"
    "v.x=v.r*Math.cos(v.a+82*v.pull);"
    "v.y=.14+.26*Math.abs(Math.sin(180*Math.min(1,v.u/.34)))*(1-v.pull)+1.01*v.pull+.18*Math.sin(180*v.pull);"
    "v.z=v.r*Math.sin(v.a+82*v.pull)+.17*v.pull;"
    "v.turn=0;"
    "v.frame=v.u<.09?0:(v.u<.73?(1+Math.mod(Math.floor(v.u*8),2)):(v.u<.89?3:4));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.77+.18*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:essence_pickup",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/essence_pickup"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.473
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 27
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
