"""물잠자리 사냥 · 푸른 잠자리가 허공에 멈춰 날갯짓하다가 한 번 아래로 급강하해 수면을 찍고 날아갑니다."""
from pixels import sprite, strip

TAGS = ['drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.93}
SECONDS = 5.86
COLORS = {'k': '173240', 'a': '175866', 'b': '218e8d', 'c': '32b391', 'd': '6fdcaa', 'e': 'c1f9ce', 'f': 'f7ffe4', 'g': '599cf2', 'x': 'bfe7ff'}
TILES = [
    (3, 4, """
..dx..
..bb..
..a...
"""),
    (1, 1, """
.xx....xx.
..gx..xg..
...xbdx...
...dccd...
..xgbbgx..
.xx.bg.xx.
....ag....
....ag....
....a.....
"""),
    (1, 2, """
....dd....
xxxgbbgxxx
.gxgccggx.
..g.bb.g..
....ag....
....ag....
....a.....
"""),
    (1, 2, """
...x..x...
...gbbg...
...gddg...
...gbbg...
...xagx...
....ag....
....a.....
"""),
    (2, 4, """
..x...x
....g..
...a...
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 12, 12)


UPDATE = (
    "v.birth=2.81-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,1);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.time=v.t-(.07+.36*v.j);"
    "v.d=2.19;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.dive=Math.max(0,1-Math.abs(v.u-.61)*7);"
    "v.x=v.hand*(-1.16+1.34*Math.min(1,v.u*3)+1.08*Math.max(0,(v.u-.73)/.27));"
    "v.y=.98+.05*Math.sin(950*v.u)-.79*v.dive+.71*Math.max(0,(v.u-.73)/.27);"
    "v.z=.46*v.hand+.24*Math.sin(v.u*360);"
    "v.turn=v.hand*(14-39*v.dive);"
    "v.frame=v.u<.055?0:(v.u>.92?4:(1+Math.mod(Math.floor(36*v.u),3)));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.8):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:river_darter",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/river_darter"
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
                "max_lifetime": "2.81-v.emitter_age"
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
            },
            "minecraft:particle_appearance_lighting": {}
        }
    }
}
