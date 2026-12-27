"""지독한 악취 · 겨드랑이에서 눅눅한 황토색 냄새가 뭉게뭉게 피어오릅니다. 냄새를 맡은 파리 두 마리가 팔 주위를 어지럽게 맴돕니다."""
from pixels import sprite, strip

TAGS = ['creature', 'cloud']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.539}
SECONDS = 5.078
COLORS = {'k': '162328', 'a': '335630', 'b': '628b30', 'c': '9cbd3c', 'd': 'c9e64b', 'g': '916835', 'x': 'c9a149', 'y': '9fbbbf', 'z': 'f3452e'}
TILES = [
    (2, 3, """
gxg
gg.
"""),
    (1, 1, """
..gx.
.xx..
gxg..
ggxx.
.ggg.
"""),
    (1, 1, """
..dxg.
.dxgg.
.xx...
..cxg.
.gxgg.
.g....
"""),
    (1, 1, """
.cc.g.
..cxg.
...gg.
x.....
g..c..
"""),
    (1, 2, """
.b...c
g.....
..x...
"""),
    (1, 2, """
.y.y.
.kkkz
.aa..
"""),
    (1, 2, """
.y..y.
yykkyy
.akkz.
"""),
    (1, 3, """
..kkz
.ayyy
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=2.399-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,5);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.a=137.51*v.j;"
    "v.time=v.t-(v.j<4?.112+.237*v.j:.337+.173*(v.j-4));"
    "v.d=v.j<4?1.146:1.628;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.r=897*v.u+v.a;"
    "v.x=v.j<4?v.hand*(.312+.083*v.i+.188*v.e+.061*Math.cos(532*v.u)):v.hand*(.659+.194*Math.cos(v.r));"
    "v.y=v.j<4?1.092+.681*v.e:1.358+.208*Math.sin(v.r)+.176*Math.cos(487*v.u);"
    "v.z=v.j<4?.163:.163+.31*Math.cos(628*v.u);"
    "v.turn=v.j<4?15*Math.cos(v.a+489*v.u):28*Math.cos(v.r);"
    "v.frame=v.j<4?Math.min(4,Math.floor(v.u*5)):v.u<.213?5:6+Math.mod(Math.floor(v.u*22),2);"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(v.j<4?.839:.632):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:stench_flies",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/stench_flies"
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
                "max_lifetime": "2.399-v.emitter_age"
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
                    "texture_height": 64,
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
