"""수풀 속 올빼미 · 수풀 속에서 한 쌍의 금빛 눈이 번쩍 뜨입니다. 부리를 살짝 드러내고 옆을 살핀 뒤 눈을 감춥니다."""
from pixels import sprite, strip

TAGS = ['glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.95}
SECONDS = 5.9
COLORS = {'k': '261e26', 'a': '513327', 'b': '8a502d', 'c': 'bb7141', 'd': 'df9e5b', 'e': 'ffd595', 'f': 'fff3ce'}
TILES = [
    (3, 7, """
.bc...cb.
"""),
    (3, 7, """
.cd...dc.
.ab...ba.
"""),
    (1, 5, """
a...........a
.bdde...eddb.
.ceke...ekec.
..bcb...bcb..
......d......
......a......
"""),
    (1, 5, """
a...........a
.bdde...eddb.
.ceek...eekc.
..bcb...bcb..
......d......
......a......
"""),
    (1, 6, """
.aa.......aa.
..bcd...dcb..
......c......
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 16, 16)


UPDATE = (
    "v.birth=2.83-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,2);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.08+.52*v.j);"
    "v.d=1.59-.08*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=v.hand*(v.j==0?0:1.06);"
    "v.y=1.07+.77*v.q;"
    "v.z=.36*Math.cos(v.a);"
    "v.turn=0;"
    "v.frame=(v.u<0.07?0:(v.u<0.15?1:(v.u<0.38?2:(v.u<0.65?3:(v.u<0.77?4:(v.u<0.87?2:(v.u<0.94?1:0)))))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:canopy_blink",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/canopy_blink"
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
                "max_lifetime": "2.83-v.emitter_age"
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
                    "0.5*v.size",
                    "0.5*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 16,
                    "texture_height": 80,
                    "uv": [
                        "v.flip<0?16:0",
                        "16*v.frame"
                    ],
                    "uv_size": [
                        "16*v.flip",
                        16
                    ]
                }
            }
        }
    }
}
