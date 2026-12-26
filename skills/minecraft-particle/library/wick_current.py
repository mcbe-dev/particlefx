"""수중 횃불 소등 · 물에 닿은 불꽃이 심지 쪽으로 줄어들고 마지막 주황 불씨가 기포 속에서 꺼집니다."""
from pixels import sprite, strip

TAGS = ['glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 1.72}
SECONDS = 3.44
COLORS = {'k': '35192a', 'a': '75202b', 'b': 'b03826', 'c': 'dc5423', 'd': 'f99c20', 'e': 'ffe064', 'f': 'fff6bb', 'g': '3877ae', 'x': '89ddfc', 'y': 'e2ffff'}
TILES = [
    (1, 1, """
..e.
.edd
dffc
ccbb
"""),
    (1, 1, """
.fd.
eccb
.ba.
"""),
    (1, 1, """
.xx.
xdeg
gcbg
.gg.
"""),
    (1, 1, """
.yx.
y..g
g..g
.gg.
"""),
    (1, 2, """
y..x
..g.
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 6, 6)


UPDATE = (
    "v.birth=1.6-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,3);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.time=v.t-(v.j==0?.08:.36+.097*v.j);"
    "v.d=v.j==0?1.22:.87;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=v.j==0?0:.31*v.u*Math.cos(v.a);"
    "v.y=.63+(v.j==0?.69*Math.max(0,(v.u-.29)/.71):.79*v.u);"
    "v.z=.29*Math.sin(v.a)*v.u;"
    "v.turn=0;"
    "v.frame=v.j==0?(v.u<.14?0:(v.u<.29?1:(v.u<.52?2:(v.u<.83?3:4)))):(v.u<.71?3:4);"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(v.j==0?1.25:.62):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:wick_current",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/wick_current"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.223
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 12
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.6-v.emitter_age"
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
                    "0.1875*v.size",
                    "0.1875*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 6,
                    "texture_height": 30,
                    "uv": [
                        "v.flip<0?6:0",
                        "6*v.frame"
                    ],
                    "uv_size": [
                        "6*v.flip",
                        6
                    ]
                }
            }
        }
    }
}
