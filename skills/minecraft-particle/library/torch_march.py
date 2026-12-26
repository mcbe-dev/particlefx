"""이정표 점화 · 안쪽으로 이어진 길 양옆의 작은 화로가 가까운 곳부터 한 쌍씩 켜지고 먼 쪽만 잠시 더 남습니다."""
from pixels import sprite, strip

TAGS = ['glow']
PREVIEW = {'width': 5.01, 'height': 3.85, 'focus_z': 1.35, 'body': True, 'floor': 0, 'every': 3.29}
SECONDS = 6.58
COLORS = {'k': '35192a', 'a': '75202b', 'b': 'b03826', 'c': 'dc5423', 'd': 'f99c20', 'e': 'ffe064', 'f': 'fff6bb', 'g': '786777', 'x': 'b6a197'}
TILES = [
    (1, 5, """
.xgx.
.aga.
"""),
    (2, 3, """
.c..
.db.
xggx
.aga
"""),
    (1, 1, """
..f..
.eed.
.ddc.
.cbc.
xgggx
.aga.
"""),
    (1, 1, """
..e..
.fe..
dffdc
cddbb
xgggx
.aga.
"""),
    (1, 4, """
.d..e
..c..
.ggx.
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=3.17-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,7);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.11+.238*v.i);"
    "v.d=1.91;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=v.hand*.86;"
    "v.y=.014+0.1875*(1.23);"
    "v.z=.63+.69*v.i;"
    "v.turn=0;"
    "v.frame=v.u<.11?0:(v.u<.2?1:(v.u<.8?2+Math.mod(Math.floor(16*v.u+v.q),2):(v.u<.9?4:0)));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.23):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:torch_march",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/torch_march"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.423
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 24
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "3.17-v.emitter_age"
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
