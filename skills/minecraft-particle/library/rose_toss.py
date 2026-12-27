"""무대로 던진 장미 · 객석 쪽에서 날아온 세 송이 장미가 서로 다른 높이의 포물선을 그리며 발치에 내려앉습니다."""
from pixels import sprite, strip

TAGS = ['drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.26}
SECONDS = 4.52
COLORS = {'a': '8b224a', 'b': 'cc3c58', 'c': 'ff7982', 'd': 'ffa687', 'g': '68af4d', 'x': '25774b'}
TILES = [
    (4, 5, """
dcb
bba
"""),
    (3, 4, """
.cdc..
dcabb.
.bbb..
....gx
"""),
    (2, 2, """
.ddc...
dcabb..
bcbbg..
.aaxg..
...xgg.
..g.x..
.....x.
"""),
    (1, 2, """
.ddc.....
dcbbb....
acbbg....
.abgxx...
...xgxx..
..gg.x...
......x..
.......x.
"""),
    (3, 4, """
cd...a
..g.x.
...x..
"""),
    (3, 5, """
a...x
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 12, 12)


UPDATE = (
    "v.birth=2.12-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,2);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.083+.223*v.j);"
    "v.d=1.395;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.r=Math.min(1,1.36*v.u);"
    "v.x=v.hand*(1.501-1.07*v.e)+.243*v.i;"
    "v.y=.133+.47*(1-v.r)+(.774+.339*v.q)*Math.sin(180*v.r);"
    "v.z=1.327-.933*v.e;"
    "v.turn=v.hand*(71+221*v.r);"
    "v.frame=(v.u<0.1?0:(v.u<0.26?1:(v.u<0.46?2:(v.u<0.77?3:(v.u<0.92?4:5)))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(0.931):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:rose_toss",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/rose_toss"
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
                "max_lifetime": "2.12-v.emitter_age"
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
                    "texture_height": 72,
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
