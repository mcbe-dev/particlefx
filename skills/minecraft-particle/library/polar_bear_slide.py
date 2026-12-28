"""북극곰의 배밀기 · 무게에 눌린 눈덩이가 배 양옆에서 굴러 나오며 긴 물결처럼 뒤로 밀립니다."""
# Spawn at the exact surface impact coordinates.
from pixels import sprite, strip

TAGS = ['burst', 'trail']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.31}
SECONDS = 4.62
COLORS = {'k': '212537', 'a': '424361', 'b': '657191', 'c': '92aed1', 'd': 'b8e3e4', 'e': 'e6fffa', 'f': 'ffffff'}
TILES = [
    (1, 3, """
.eeee..
eedddcb
.dccbaa
"""),
    (1, 3, """
..eeeee.
.edccddc
ed..cccb
.dcbaaa.
"""),
    (1, 3, """
.eed..e.
dc..b.ca
ba...a..
"""),
    (2, 4, """
.d..b.
c..a.a
"""),
    (3, 4, """
d..c
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.17-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,15);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.a=137.51*v.j;"
    "v.sa=Math.sin(v.a);"
    "v.time=v.t-(.13+.114*v.i);"
    "v.d=0.99;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.x=v.hand*(.33+.69*v.e);"
    "v.y= .17+.23*Math.abs(Math.sin(419*v.u))+.09*v.sa;"
    "v.z=1.27-.31*v.i-.87*v.e;"
    "v.turn=v.hand*273*v.u;"
    "v.frame=(v.u<0.17?0:(v.u<0.33?1:(v.u<0.57?2:(v.u<0.79?3:4))));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.12):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:polar_bear_slide",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/polar_bear_slide"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.823
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 48
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.17-v.emitter_age"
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
                    "texture_height": 50,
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
