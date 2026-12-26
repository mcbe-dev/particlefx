"""바다피클 발광 · 잠든 바다피클이 한 마디씩 자라며 꼭대기의 초록 불빛이 차례로 켜지고 꺼집니다."""
from pixels import sprite, strip

TAGS = ['glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 3.33}
SECONDS = 6.66
COLORS = {'k': '173240', 'a': '175866', 'b': '218e8d', 'c': '32b391', 'd': '6fdcaa', 'e': 'c1f9ce', 'f': 'f7ffe4', 'g': '7bb733', 'x': 'deff5b'}
TILES = [
    (3, 6, """
.bc.
caba
baak
"""),
    (2, 4, """
.cdc.
bcaab
acbab
bbaba
aaaka
"""),
    (2, 3, """
..b..
.bcbb
bccaa
acbab
bbaba
aaaka
"""),
    (2, 2, """
..x..
.xgx.
bcdda
ccaab
acbab
bbaba
aaaka
"""),
    (2, 1, """
..f..
.fxf.
.xgx.
bcdda
ccaab
acbab
bbaba
aaaka
"""),
    (2, 6, """
.c.b.
..b..
.a...
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=3.21-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,9);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.08+.101*v.j);"
    "v.d=1.87+.16*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=(.13+.75*v.r)*Math.cos(v.a);"
    "v.y=.014+0.25*(.83+.46*v.q);"
    "v.z=(.13+.75*v.r)*Math.sin(v.a);"
    "v.turn=0;"
    "v.frame=v.u<.08?0:(v.u<.17?1:(v.u<.31?2:(v.u<.79?(3+Math.mod(Math.floor(6*v.u),2)):(v.u<.92?2:5))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.83+.46*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:sea_pickle_lights",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/sea_pickle_lights"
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
                "max_lifetime": "3.21-v.emitter_age"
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
