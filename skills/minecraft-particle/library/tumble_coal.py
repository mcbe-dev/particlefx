"""튀는 불씨 · 주먹만 한 숯덩이가 바닥에서 세 번 튀어 앞으로 구르며 매번 작은 불씨로 부서집니다."""
from pixels import sprite, strip

TAGS = ['trail', 'burst']
PREVIEW = {'width': 6.15, 'height': 3.85, 'focus_z': 1.92, 'body': True, 'floor': 0, 'every': 1.85}
SECONDS = 3.7
COLORS = {'k': '34243c', 'a': '77304a', 'b': 'c14040', 'c': 'ff7337', 'd': 'ffb833', 'e': 'fff195', 'f': 'fffff7'}
TILES = [
    (2, 3, """
..f.
.def
.ecb.
..a.
"""),
    (1, 2, """
...d...
.dcddb.
eebbabc
dbakabc
.abcba.
..aaa..
"""),
    (2, 2, """
.d.cc.
ddabc.
dbaaba
.bkad.
..aa..
"""),
    (2, 3, """
..c..
.cab.
.baa.
"""),
    (4, 4, """
.b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=1.71-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,8);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.time=v.t-(.1+.38*Math.floor(v.j/3)+.05*Math.mod(v.j,3));"
    "v.d=0.59;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=Math.sin(120*v.j)*v.e*(.37+.12*v.i);"
    "v.y=.13+(1.05-.27*Math.floor(v.j/3))*v.s;"
    "v.z=.93+1.03*Math.floor(v.j/3)+1.16*v.u;"
    "v.turn=360*v.u*v.hand;"
    "v.frame=(v.u<0.09?0:(v.u<0.32?1:(v.u<0.72?2:(v.u<0.85?3:4))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(Math.mod(v.j,3)==0?1.08:.53):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:tumble_coal",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/tumble_coal"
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
                "max_lifetime": "1.71-v.emitter_age"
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
            }
        }
    }
}
