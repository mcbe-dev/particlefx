"""풀물 번짐 · 다리에 스친 잎이 옆으로 휘어 날아가고 무릎에 남은 짙은 초록 자국이 옅어집니다."""
from pixels import sprite, strip

TAGS = ['drift']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.07}
SECONDS = 4.14
COLORS = {'k': '1b3026', 'a': '355223', 'b': '588326', 'c': '83ad31', 'd': 'abcf40', 'e': 'd8ed6c', 'f': 'f9ffa6'}
TILES = [
    (1, 2, """
...dc.
.ccbba
bba...
"""),
    (1, 2, """
.ccba.
bbaca.
..a...
"""),
    (1, 3, """
cdbb..
.ba..c
"""),
    (1, 3, """
..cb.
a..b.
"""),
    (1, 3, """
.b.a.
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 8, 8)


UPDATE = (
    "v.birth=1.95-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,7);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.i=Math.floor(v.j/2);"
    "v.time=v.t-(.1+.122*v.i);"
    "v.d=v.hand>0?1.19:.87;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.side=1-2*Math.mod(v.i,2);"
    "v.loose=v.hand>0?0:Math.clamp((v.u-.18)/.82,0,1);"
    "v.x=v.side*(v.hand>0?.24:.26+.53*v.loose);"
    "v.y=v.hand>0?.371+.067*v.i:.371+.067*v.i+.27*v.s-.31*v.loose;"
    "v.z=.139+.03*Math.sin(v.i*90)+.29*v.loose;"
    "v.turn=v.side*(23+127*v.loose);"
    "v.frame=v.hand>0?(v.u<.2?0:(v.u<.48?1:(v.u<.79?2:4))):(v.u<.56?0:(v.u<.78?3:4));"
    "v.flip=v.side;"
    "v.size=(v.time>=0&&v.time<v.d)?(v.hand>0?.64:.82):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:grass_stain",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/grass_stain"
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
                "max_lifetime": "1.95-v.emitter_age"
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
                    "texture_height": 40,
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
