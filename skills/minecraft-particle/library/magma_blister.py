"""용암 수포 · 용암 위에 반구 모양의 기포가 둥글게 부풀다 꼭대기가 갈라집니다. 터져 나온 용암이 다시 웅덩이로 떨어집니다."""
from pixels import sprite, strip

TAGS = ['glow']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.15}
SECONDS = 4.3
COLORS = {'k': '35192a', 'a': '75202b', 'b': 'b03826', 'c': 'dc5423', 'd': 'f99c20', 'e': 'ffe064', 'f': 'fff6bb'}
TILES = [
    (2, 5, """
.deedd.
dcbbccb
"""),
    (1, 4, """
..ffeed..
.eedcddd.
ddccaabc
cbbbaaacb
"""),
    (1, 4, """
..e..fd..
.ed...cd.
dc....bbc
bbaa..aab
"""),
    (4, 4, """
.ed.
dcbb
.ca.
"""),
    (3, 5, """
.ccdd.
bbbaa.
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 12, 12)


UPDATE = (
    "v.birth=2.03-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,9);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.12+.068*v.j);"
    "v.d=1.41-.037*v.j;"
    "v.jump=Math.clamp((v.t-.88)/.67,0,1);"
    "v.x=Math.cos(v.a)*(.18+(.39+.633*v.r)*v.jump);"
    "v.y=.131+.079*v.r+(.45+.61*v.q)*Math.sin(180*v.jump);"
    "v.z=Math.sin(v.a)*(.15+(.37+.641*v.q)*v.jump);"
    "v.turn=0;"
    "v.frame=v.t<.46?0:(v.t<.77?1:(v.t<.94?2:(v.jump<.89?3:4)));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.18):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:magma_blister",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/magma_blister"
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
                "max_lifetime": "2.03-v.emitter_age"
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
            }
        }
    }
}
