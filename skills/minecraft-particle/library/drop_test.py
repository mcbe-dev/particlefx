"""시약 반응 · 정체 모를 시료에 떨어진 시약 한 방울이 녹색에서 자홍색으로 변하며 거품이 튀어 오릅니다."""
from pixels import sprite, strip

TAGS = ['burst', 'cloud']
PREVIEW = {'width': 3.25, 'height': 3.15, 'focus_z': 0.0, 'body': False, 'floor': 0.66, 'every': 1.92}
SECONDS = 3.84
COLORS = {'a': '4d3069', 'b': '814ea2', 'c': 'b068d5', 'd': 'df99f0', 'e': 'ffcdee', 'g': '3cb079', 'x': '91ef97', 'y': 'effec5'}
TILES = [
    (3, 3, """
..x.
.xgg
..g.
"""),
    (3, 3, """
.y.
xyg
xgg
.g.
"""),
    (1, 4, """
xgggxgg
.ggagg.
"""),
    (3, 3, """
.ee.
eddb
.cba
"""),
    (2, 3, """
.deed.
ed..cb
d...ba
.ccba.
"""),
    (2, 4, """
e....d
.c..b.
"""),
    (3, 4, """
d..b
"""),
    (4, 4, """
d
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=1.78-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,7);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(v.j==0?.08:.42+.051*v.j);"
    "v.d=v.j==0?.49:.59+.15*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=v.j==0?0:.45*v.e*Math.cos(v.a);"
    "v.y=v.j==0?.75*(1-Math.min(1,v.u*v.u/.5476)):.07+(.28+.54*v.q)*v.s;"
    "v.z=v.j==0?0:.37*v.e*Math.sin(v.a);"
    "v.turn=0;"
    "v.frame=v.j==0?(v.u<.28?0:v.u<.74?1:2):v.u<.14?3:v.u<.62?4:v.u<.81?5:v.u<.93?6:7;"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(v.j==0?1:.69+.46*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:drop_test",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/drop_test"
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
                "max_lifetime": "1.78-v.emitter_age"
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
                    "texture_height": 80,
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
