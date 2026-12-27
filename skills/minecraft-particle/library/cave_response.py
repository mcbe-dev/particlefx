"""동굴 발자국 반향 · 발뒤꿈치에서 짧은 줄무늬가 벽 쪽으로 쏘아집니다. 끝에서 더 가늘게 갈라진 뒤 무릎 높이로 되돌아옵니다."""
from pixels import sprite, strip

TAGS = ['glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.22}
SECONDS = 4.44
COLORS = {'k': '173240', 'a': '175866', 'b': '218e8d', 'c': '32b391', 'd': '6fdcaa', 'e': 'c1f9ce', 'f': 'f7ffe4'}
TILES = [
    (2, 3, """
.ce
da
"""),
    (2, 1, """
.e.
.f.
dd.
.e.
.c.
"""),
    (2, 1, """
..e.
.e..
de..
.c..
..d.
"""),
    (1, 3, """
c..d.
....b
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.1-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,5);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.time=v.t-(.113+.139*v.i);"
    "v.d=1.39;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.arc=4*v.u*(1-v.u);"
    "v.x=v.hand*(.19+1.29*v.arc);"
    "v.y=.103+.52*v.u;"
    "v.z=.119+.18*Math.sin(180*v.u);"
    "v.turn=0;"
    "v.frame=(v.u<0.13?0:(v.u<0.36?1:(v.u<0.52?2:(v.u<0.83?1:3))));"
    "v.flip=v.u<.5?v.hand:-v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.13-.49*v.u):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:cave_response",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/cave_response"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.323
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 18
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.1-v.emitter_age"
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
                    "texture_height": 32,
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
