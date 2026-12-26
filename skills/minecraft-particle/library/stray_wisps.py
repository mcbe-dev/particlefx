"""떠도는 넋 · 작은 혼불 셋이 쓰러진 자리를 맴돌며 떠오르다 꼬리부터 풀립니다."""
from pixels import sprite, strip

TAGS = ['creature', 'drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.41}
SECONDS = 4.82
COLORS = {'k': '18233c', 'a': '274167', 'b': '306792', 'c': '51bcbc', 'd': '79edef', 'e': 'b5ffff', 'f': 'f3fff7'}
TILES = [
    (4, 4, """
..e.
.ec.
.ca.
"""),
    (3, 3, """
..fe.
.efec
ceeec
.bcb.
..c..
"""),
    (2, 1, """
...edd..
..effeec
.effffed
.efkfked
.deeeedc
..dcccb.
..cdb...
...cd...
....b...
"""),
    (2, 1, """
...edd..
..effeec
.effffed
.efkfked
.deeeedc
..dcccb.
...cdb..
..cd....
.b......
"""),
    (2, 2, """
...edd..
..effeec
.effffed
.edddded
.deeeedc
..dcccb.
...cd...
...c....
"""),
    (3, 3, """
...ed.
..efe.
.eefed
..dec.
..c...
"""),
    (3, 4, """
..f..
.e..d
.....
...c.
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 12, 12)


UPDATE = (
    "v.birth=2.27-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,2);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(.12+.187*v.j);"
    "v.d=1.37+.12*v.j;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.x=(.29+.67*v.e)*Math.cos(120*v.j+135*v.u+55);"
    "v.y=.33+1.97*v.u+.084*Math.sin(v.j*130+540*v.u);"
    "v.z=(.29+.67*v.e)*Math.sin(120*v.j+135*v.u+55);"
    "v.turn=11*Math.sin(120*v.j+510*v.u);"
    "v.frame=v.u<.05?0:(v.u<.12?1:(v.u<.8?(Math.abs(v.u-.48)<.04?4:(Math.mod(Math.floor(10*v.u),2)+2)):(v.u<.92?5:6)));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.02-.13*v.j):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:stray_wisps",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/stray_wisps"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.173
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 9
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.27-v.emitter_age"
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
                    "texture_height": 84,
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
