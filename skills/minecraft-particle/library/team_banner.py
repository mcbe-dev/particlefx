"""승리의 깃발 · 양 어깨 뒤에서 파란 깃발 두 장이 사선으로 솟고 중앙의 흰 별이 바람에 물결치듯 펄럭입니다."""
from pixels import sprite, strip

TAGS = ['structure']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.218}
SECONDS = 4.436
COLORS = {'b': '406b96', 'c': '68adce', 'd': '99e2e8', 'f': 'ffffff', 'g': 'd79a47'}
TILES = [
    (2, 3, """
.ccb.
cbcgd
b..gd
"""),
    (1, 2, """
..cccgd
cccccgd
bbbbcgd
..bbcgd
.....gd
"""),
    (1, 1, """
....cccg
cbcccfcg
bccfffbg
cccffcbg
bbcfbfbg
...bbbcg
.......g
"""),
    (1, 1, """
.ccbcccg
cccccfcg
bbcfffbg
..ccffbg
..cfbfcg
.....cbg
.......g
"""),
    (1, 3, """
bbb..c.
..bbb.g
...bb.g
"""),
    (1, 4, """
...b..g
.b..b..
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.078-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,1);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.time=v.t-(0.116);"
    "v.d=1.694;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.hand*(.217+.482*v.e);"
    "v.y=1.282+.719*v.e;"
    "v.z=-0.17;"
    "v.turn=v.hand*(42-21*v.s);"
    "v.frame=v.u<.11?0:v.u<.23?1:v.u<.76?2+Math.mod(Math.floor(v.u*11),2):v.u<.91?4:5;"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.253):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:team_banner",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/team_banner"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.123
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 6
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.078-v.emitter_age"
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
