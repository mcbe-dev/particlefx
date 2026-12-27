"""동공 지진 · 두 눈이 크게 뜨이면서 검은 동공이 점만큼 작아지고 떨립니다. 한 번 꾹 감았다 뜨면 커다란 눈이 원래대로 돌아옵니다."""
from pixels import sprite, strip

TAGS = ['icon']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 1.834}
SECONDS = 3.668
COLORS = {'k': '241f36', 'a': '45425e', 'b': '686686', 'c': '8c9bb3', 'd': 'b8c5ce', 'e': 'e5f3f0'}
TILES = [
    (3, 4, """
bbba
"""),
    (2, 3, """
.dee.
ekked
ekkeb
.bba.
"""),
    (1, 2, """
.eeeee.
eeeeeed
eeekeed
eeeeeeb
.cbbbb.
"""),
    (1, 2, """
.eeeee.
eeeeeed
eekeeed
eeeeeeb
.cbbbb.
"""),
    (2, 3, """
.eeed.
eekked
eekkeb
.cbbb.
"""),
    (2, 4, """
aaaab
.bbba
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=1.694-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,1);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.time=v.t-(0.113);"
    "v.d=1.278;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.hand*.137+.022*Math.sin(2081*v.time)*v.s;"
    "v.y=1.618+.009*Math.cos(1801*v.u);"
    "v.z=0.263;"
    "v.turn=0;"
    "v.frame=v.u<.08?0:v.u<.17?1:v.u<.62?2+Math.mod(Math.floor(v.time*12),2):v.u<.717?5:v.u<.84?4:v.u<.93?1:0;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.546):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:wide_pupils",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/wide_pupils"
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
                "max_lifetime": "1.694-v.emitter_age"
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
