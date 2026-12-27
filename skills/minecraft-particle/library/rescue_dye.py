"""설산 조난 연막 · 한 손에 쥔 조난 연막통에서 주황 연기가 올라옵니다. 강한 옆바람이 연기를 어깨 높이에서 바깥쪽으로 길게 끌고 갑니다."""
from pixels import sprite, strip

TAGS = ['cloud']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.85}
SECONDS = 5.7
COLORS = {'k': '4d202f', 'a': '8e2926', 'b': 'c8401e', 'c': 'ef541a', 'd': 'ff812e', 'e': 'ffbe5d', 'f': 'fff4c4'}
TILES = [
    (3, 4, """
.ee.
.db.
"""),
    (2, 3, """
.eff.
dedcd
.cbb.
"""),
    (2, 3, """
..ede.
.efdcc
ddcbbb
.bbab.
"""),
    (1, 3, """
.dec..cd
cdbcdcc.
b..bbc..
"""),
    (1, 4, """
c..d..b.
.a..c...
"""),
    (2, 4, """
b....d
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 10, 10)


UPDATE = (
    "v.birth=2.73-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-.001),0,12);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.a=137.51*v.j;"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.r=Math.mod(5*v.j+3,13)/12;"
    "v.time=v.t-(.12+.083*v.j);"
    "v.d=1.29+.113*v.q;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.arc=4*v.u*(1-v.u);"
    "v.lift=Math.clamp(v.u/.34,0,1);"
    "v.wind=Math.clamp((v.u-.22)/.78,0,1);"
    "v.x=-.437-.057*Math.sin(697*v.u)-1.38*v.wind;"
    "v.y=.884+.496*v.lift+.391*v.wind+.179*v.r*v.arc;"
    "v.z=.264+.19*Math.cos(v.a)*v.s;"
    "v.turn=21*v.hand*v.s;"
    "v.frame=(v.u<0.089?0:(v.u<0.24?1:(v.u<0.46?2:(v.u<0.71?3:(v.u<0.91?4:5)))));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(.69+.44*v.wind+.15*v.r):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:rescue_dye",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/rescue_dye"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.673
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 39
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.73-v.emitter_age"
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
