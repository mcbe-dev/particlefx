"""유빙 방패 · 세 갈래 얼음판이 허리 앞에서 빈틈없이 맞물려 한 칸 밀려나고 아래부터 으스러집니다."""
from pixels import sprite, strip

TAGS = ['structure', 'magic']
PREVIEW = {'width': 4.05, 'height': 3.85, 'focus_z': 0.91, 'body': True, 'floor': 0, 'every': 1.94}
SECONDS = 3.88
COLORS = {'k': '182644', 'a': '285078', 'b': '287ea7', 'c': '27bed0', 'd': '72eef1', 'e': 'c5fbfc', 'f': 'f8ffff'}
TILES = [
    (1, 7, """
..........................
..........................
..........................
..........................
..........................
..........................
d.........................
..........................
..........................
..........................
cbbdbcaabacbbabacbbbcbaaca
.cbbaabbaaabcbbbaacbaaaba.
..cbbbaaa..cbbbaaa..bbaa..
...aaa......aaaa.....aa...
"""),
    (1, 7, """
..........................
..........................
..........................
..........................
e.........................
e.........................
dcbbcddbbc................
dcbbcdbbc.................
dcbbddbca.................
dbbddbcaa.................
cbbdbcaabacbbabacbbbcbaaca
.cbbaabbaaabcbbbaacbaaaba.
..cbbbaaa..cbbbaaa..bbaa..
...aaa......aaaa.....aa...
"""),
    (1, 7, """
..........................
..........................
.e........................
.eedcccded................
edddccdedd................
edcccdeddb................
dcbbcddbbccddbbcccb.......
dcbbcdbbcbcdcbcbcb........
dcbbddbcabcbdcabcb........
dbbddbcaaacdbcaaab........
cbbdbcaabacbbabacbbbcbaaca
.cbbaabbaaabcbbbaacbaaaba.
..cbbbaaa..cbbbaaa..bbaa..
...aaa......aaaa.....aa...
"""),
    (1, 7, """
...effe...................
..efefce..e...............
.efeecccdef...............
.eedcccdedddcccdedc.......
edddccdeddcccdeddbc.......
edcccdeddbccdeddcbb.......
dcbbcddbbccddbbcccbbddbbcc
dcbbcdbbcbcdcbcbcbbddbcabc
dcbbddbcabcbdcabcbbdbcbabc
dbbddbcaaacdbcaaabdbcbcabc
cbbdbcaabacbbabacbbbcbaaca
.cbbaabbaaabcbbbaacbaaaba.
..cbbbaaa..cbbbaaa..bbaa..
...aaa......aaaa.....aa...
"""),
    (1, 7, """
...effe....effee..........
..efefce..efefcce..e......
.efeecccdefeecccdcef......
.eedcccdedddcccdedccccdedc
edddccdeddcccdeddbcccdecdc
edcccdeddbccdeddcbbccdedbc
dcbbcddbbccddbbcccbbddbbcc
dcbbcdbbcbcdcbcbcbbddbcabc
dcbbddbcabcbdcabcbbdbcbabc
dbbddbcaaacdbcaaabdbcbcabc
cbbdbcaabacbbabacbbbcbaaca
.cbbaabbaaabcbbbaacbaaaba.
..cbbbaaa..cbbbaaa..bbaa..
...aaa......aaaa.....aa...
"""),
    (1, 7, """
...effe....effee....eff...
..efefce..efefcce..efdce..
.efeecccdefeecccdcefeccdc.
.eedcccdedddcccdedccccdedc
edddccdeddcccdeddbcccdecdc
edcccdeddbccdeddcbbccdedbc
dcbbcddbbccddbbcccbbddbbcc
dcbbcdbbcbcdcbcbcbbddbcabc
dcbbddbcabcbdcabcbbdbcbabc
dbbddbcaaacdbcaaabdbcbcabc
cbbdbcaabacbbabacbbbcbaaca
.cbbaabbaaabcbbbaacbaaaba.
..cbbbaaa..cbbbaaa..bbaa..
...aaa......aaaa.....aa...
"""),
    (1, 7, """
...effe....effee....eff...
..efefce..efefcce..efdce..
.efeecccdefeecccdcefeccdc.
.eedcccdedddcccdedccccdedc
edddccdeddcccdeddbcccdecdc
edcccdeddbccdeddcbbccdedbc
dcbbcddbbccddbbcccbbddbbcc
dcbbcdbbcbcdcbcbcbbddbcabc
dcbbddbcabcbdcabcbbdbcbabc
dbbddbcaaacdbcaaabdbcbcabc
cbbdbcaabacbbabacbbbcbaaca
.cbbaabbaaabcbbbaacbaaaba.
..cbbbaaa..cbbbaaa..bbaa..
...aaa......aaaa.....aa...
"""),
    (1, 7, """
...effe....effee....eff...
..efefce..efefcce..efdce..
.efeecccdefeecccdcefeccdc.
.eedcccdedddcccdedccccdedc
edddccdeddcccdeddbcccdecdc
edcccdeddbccdeddcbbccdedbc
dcbbcddbbccddbbcccbbddbbcc
dcbbcdbbcbcdcbcbcbbddbcabc
dcbbddbcabcbdcabcbbdbcbabc
dbbddbcaaacdbcaaabdbcbcabc
cbbdbcaabacbbabacbbbcbaaca
.cbbaabbaaabcbbbaacbaaaba.
..cbbbaaa..cbbbaaa..bbaa..
...aaa......aaaa.....aa...
"""),
    (1, 7, """
...effe....effee....eff...
..efefce..efefcce..efdce..
.efeecccdefeecccdcefeccdc.
.eedcccdedddcccdedccccdedc
edddccdeddcccdeddbcccdecdc
edcccdeddbccdeddcbbccdedbc
dcbbcddbbccddbbcccbbddbbcc
dcbbcdbbcbcdcbcbcbbddbcabc
dcbbddbcabcbdcabcbbdbcbabc
dbbddbcaaacdbcaaabdbcbcabc
cbbdbcaabacbbabacbbbcbaaca
........aaabcbbbaacbaaaba.
........a..cbbbaaa..bbaa..
............aaaa.....aa...
"""),
    (1, 7, """
...effe....effee....eff...
..efefce..efefcce..efdce..
.efeecccdefeecccdcefeccdc.
.eedcccdedddcccdedccccdedc
edddccdeddcccdeddbcccdecdc
.dcccdeddbccdeddcbbccdedbc
.cbbcddbbccddbbcccbbddbbcc
dcbbcdbbcbcdcbcbcbbddbcabc
.........bcbdcabcbbdbcbabc
.........acdbcaaabdbcbcabc
.........acbbabacbbbcbaaca
.................acbaaaba.
.................a..bbaa..
.....................aa...
"""),
    (1, 7, """
...effe....effee....eff...
..efefce..efefcce..efdce..
..feecccdefeecccdcefeccdc.
.eedcccdedddcccdedccccdedc
.dddccdeddcccdeddbcccdecdc
..........ccdeddcbbccdedbc
..........cddbbcccbbddbbcc
.........bcdcbcbcbbddbcabc
..................bdbcbabc
..................dbcbcabc
..................bbcbaaca
..........................
..........................
..........................
"""),
    (1, 7, """
...effe....effee....eff...
..efefce..efefcce..efdce..
...........eecccdcefeccdc.
..........ddcccdedccccdedc
..........cccdeddbcccdecdc
...................ccdedbc
...................bddbbcc
..................bddbcabc
..........................
..........................
..........................
..........................
..........................
..........................
"""),
    (1, 7, """
...effe....effee....eff...
...........fefcce..efdce..
....................eccdc.
...................cccdedc
...................ccdecdc
..........................
..........................
..........................
..........................
..........................
..........................
..........................
..........................
..........................
"""),
    (1, 7, """
...effe....effee....eff...
....................fdce..
..........................
..........................
..........................
..........................
..........................
..........................
..........................
..........................
..........................
..........................
..........................
..........................
"""),
]


def texture():
    frames = []
    for left, top, rows in TILES:
        art = sprite(rows.split(), COLORS)
        frames.append({(x+left, y+top): c for (x, y), c in art.items()})
    return strip(frames, 28, 28)


UPDATE = (
    "v.birth=1.8-v.particle_lifetime;"
    "v.id=Math.clamp(Math.floor(v.birth*20-0.001),0,1);"
    "v.side=1-2*Math.mod(v.id,2);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(0.13);"
    "v.d=1.54;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.s=Math.sin(180*v.u);"
    "v.x=0;"
    "v.y=.86+.18*v.s;"
    "v.z=.83+.93*v.e;"
    "v.turn=0;"
    "v.frame=v.u<.31?Math.min(5,Math.floor(19.35*v.u)):(v.u<.62?6:Math.min(13,7+Math.floor(18.42*(v.u-.62))));"
    "v.flip=v.side;"
    "v.size=(v.time>=0&&v.time<v.d)?(1.13):0;"
    "v.axis=v.h-90+(0);"
    "v.pitch=12;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:floe_cover",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/floe_cover"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.11
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 6
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.8-v.emitter_age"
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
                "rotation": "v.turn*v.side"
            },
            "minecraft:particle_appearance_billboard": {
                "size": [
                    "0.875*v.size",
                    "0.875*v.size"
                ],
                "facing_camera_mode": "direction_z",
                "uv": {
                    "texture_width": 28,
                    "texture_height": 392,
                    "uv": [
                        "v.flip<0?28:0",
                        "28*v.frame"
                    ],
                    "uv_size": [
                        "28*v.flip",
                        28
                    ]
                },
                "direction": {
                    "mode": "custom",
                    "custom_direction": [
                        "-v.side*Math.sin(v.axis)*Math.cos(v.pitch)",
                        "v.side*Math.sin(v.pitch)",
                        "v.side*Math.cos(v.axis)*Math.cos(v.pitch)"
                    ]
                }
            }
        }
    }
}
