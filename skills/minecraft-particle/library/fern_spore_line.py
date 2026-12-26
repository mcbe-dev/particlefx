"""포자 밟기 · 발끝에 닿은 둥근 포자주머니가 반으로 갈라집니다. 보라색 가루가 낮게 퍼지고 노란 씨점만 잠시 남습니다."""
from pixels import sprite, strip

TAGS = ['cloud']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.17}
SECONDS = 4.34
COLORS = {'k': '261f31', 'a': '4d3154', 'b': '774174', 'c': 'a1579f', 'd': 'd68dc3', 'e': 'f8c8d5', 'f': 'fff1e0', 'g': 'f9b74b', 'x': 'f9e896'}
TILES = [
    (1, 2, """
.edd.
edccb
.aaba
"""),
    (1, 2, """
.dgxd.
cgccb
.baaa
"""),
    (1, 3, """
db..cb
ab..ba
"""),
    (1, 2, """
.ed.x.
cdbe.
..aca
"""),
    (1, 3, """
.d.x.
b....a
"""),
    (1, 3, """
x...g
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.05-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,8);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(v.j<2?.09:.35+.059*v.j);"
    "v.d=v.j<2?1.07:1.04+.11*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.fly=v.j<2?0:1;"
    "v.x=v.hand*(.19+.49*v.e*v.fly);"
    "v.y=.092+v.fly*(.26+.4*v.r)*v.s;"
    "v.z=.253+.52*v.fly*v.e*Math.cos(v.a);"
    "v.turn=0;"
    "v.frame=v.j<2?(v.u<.16?0:(v.u<.39?1:(v.u<.79?2:5))):(v.u<.38?3:(v.u<.72?4:5));"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(v.j<2?1.03:.81):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:fern_spore_line",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/fern_spore_line"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.473
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 27
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.05-v.emitter_age"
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
                    "texture_height": 48,
                    "uv": [
                        "v.flip<0?8:0",
                        "8*v.frame"
                    ],
                    "uv_size": [
                        "8*v.flip",
                        8
                    ]
                }
            },
            "minecraft:particle_appearance_lighting": {}
        }
    }
}
