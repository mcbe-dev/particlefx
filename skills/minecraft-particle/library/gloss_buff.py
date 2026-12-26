"""유물 광택 · 청동 유물 표면을 따라 녹청 조각이 떨어지고 그 사이로 닦인 금속의 반사광이 지나갑니다."""
from pixels import sprite, strip

TAGS = ['drift', 'glow']
PREVIEW = {'width': 3.25, 'height': 3.15, 'focus_z': 0.0, 'body': False, 'floor': 0.9, 'every': 1.89}
SECONDS = 3.78
COLORS = {'a': '77391f', 'd': 'ffd85b', 'e': 'fff6be', 'f': 'fffff3', 'g': '237668', 'x': '66b88b'}
TILES = [
    (1, 1, """
xxg
xgg
gaa
"""),
    (1, 1, """
xg.
gaa
.a.
"""),
    (2, 2, """
g.
.a
"""),
    (2, 2, """
g
"""),
    (1, 1, """
.f.
efe
.e.
"""),
    (2, 2, """
e
d
"""),
    (2, 2, """
d
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 6, 6)


UPDATE = (
    "v.birth=1.75-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,11);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.114+.104*v.i+.044*v.j*.5);"
    "v.d=v.hand==1?.61:.32;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.x=.127*(v.i-2.5)+.1*v.u;"
    "v.y=v.hand==1?-.62*v.u*v.u:.13*v.s;"
    "v.z=.28*v.u*v.q;"
    "v.turn=v.hand==1?310*v.u:0;"
    "v.frame=v.hand==1?Math.min(3,Math.floor(4*v.u)):4+Math.min(2,Math.floor(3*v.u));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:gloss_buff",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/gloss_buff"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.623
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 36
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.75-v.emitter_age"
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
                    "texture_height": 42,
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
