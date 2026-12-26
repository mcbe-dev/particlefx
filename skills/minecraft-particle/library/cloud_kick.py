"""구름 딛기 · 공중에서 발을 구른 지점의 흰 구름이 옆으로 밀려나고 작은 소용돌이로 풀립니다."""
from pixels import sprite, strip

TAGS = ['cloud', 'burst']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 1.25}
SECONDS = 2.5
COLORS = {'k': '384a75', 'a': '596e97', 'b': '758eb6', 'c': '92abd0', 'd': 'b4d6ee', 'e': 'dff3fb', 'f': 'ffffff'}
TILES = [
    (4, 5, """
..fe..
.feed.
edcdc.
.dbc..
"""),
    (1, 3, """
....fff....
..ffeeef...
.feedeffed.
.dfedeeedc
edeeeddcc.
.ddcccbb..
...bb.....
"""),
    (1, 2, """
...fffff....
..ffeeeff...
.feddddefe..
.ec...cefe..
ed..ededee..
dc..ddeddc..
cd...dddc...
.dc....c....
..bcc.......
"""),
    (2, 4, """
....ffe...
..fff.ef..
.ed....e.c
dc...ced..
c...dd.c..
.c...cc...
"""),
    (3, 4, """
...e....
..d...c.
........
.b......
....c...
"""),
    (4, 6, """
..d...
....c.
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 14, 14)


UPDATE = (
    "v.j=v.particle_random_1*20;"
    "v.t=v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(0.035+.075*v.particle_random_4);"
    "v.d=.56+.23*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.r=.12+(.54+.58*v.q)*v.e;"
    "v.x=v.r*Math.cos(v.a);"
    "v.y=.34-.15*v.e-.11*v.u*v.u+.08*v.s;"
    "v.z=v.r*Math.sin(v.a);"
    "v.turn=(2*v.particle_random_3-1)*90*v.u;"
    "v.frame=v.u<.125?0:(v.u<.31?1:(v.u<.53?2:(v.u<.69?3:(v.u<.87?4:5))));"
    "v.flip=Math.cos(v.a)>0?1:-1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.75+.33*v.particle_random_2):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:cloud_kick",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/cloud_kick"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.673
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 13
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": 1.11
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
                    "0.4375*v.size",
                    "0.4375*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 14,
                    "texture_height": 84,
                    "uv": [
                        "v.flip<0?14:0",
                        "14*v.frame"
                    ],
                    "uv_size": [
                        "14*v.flip",
                        14
                    ]
                }
            }
        }
    }
}
