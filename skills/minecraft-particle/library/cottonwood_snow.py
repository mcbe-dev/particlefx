"""버드나무 꽃가루 · 작은 솜털이 높이와 속도를 달리해 옆으로 흘러갑니다. 가끔 돌풍에 휘말린 한 줌만 되솟습니다."""
from pixels import sprite, strip

TAGS = ['drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 3.72}
SECONDS = 7.44
COLORS = {'k': '5c6654', 'a': '889467', 'b': 'a2b48e', 'c': 'c3d4a3', 'd': 'e5e5c4', 'e': 'fff7d7', 'f': 'fffff8'}
TILES = [
    (1, 2, """
.d.
ec.
"""),
    (1, 1, """
.e.
fef
.d.
"""),
    (1, 2, """
.fe
ed.
"""),
    (1, 2, """
.d..
..e
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 6, 6)


UPDATE = (
    "v.j=v.particle_random_1*20;"
    "v.t=v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(1.07*v.particle_random_2);"
    "v.d=2.09+.26*v.particle_random_3;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.x=-1.42+2.72*v.u+.094*Math.sin(v.a+452*v.u);"
    "v.y=.14+(.63+1.57*v.q)*(1-.83*v.u)+.079*Math.sin(v.a+667*v.u)+(v.r>.65?.54*v.s*v.s:0);"
    "v.z=1.16*Math.sin(v.a)+.23*v.u;"
    "v.turn=v.a+147*v.u;"
    "v.frame=v.u<.09?0:(v.u>.87?3:1+Math.mod(Math.floor(10*v.u+v.q),2));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.71+.27*v.r):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:cottonwood_snow",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/cottonwood_snow"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.05
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 15
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": 3.6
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
                    "texture_height": 24,
                    "uv": [
                        "v.flip<0?6:0",
                        "6*v.frame"
                    ],
                    "uv_size": [
                        "6*v.flip",
                        6
                    ]
                }
            },
            "minecraft:particle_appearance_lighting": {}
        }
    }
}
