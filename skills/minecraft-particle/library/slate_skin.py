"""돌가죽 · 발치의 돌조각이 몸에 달라붙어 갑옷처럼 굳고, 동시에 금이 가며 떨어집니다."""
from pixels import rgb, sprite, strip

TAGS = ['structure', 'burst']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': True, 'floor': 0, 'every': 2.71}
SECONDS = 5.42
COLORS = {
    "k": "1b1d28", "a": "313340", "b": "494e5f", "c": "626a77",
    "d": "818893", "e": "a5a8a8", "f": "d2d3c7", "g": "ffda87",
}

# Each chip keeps its own bedding, chipped corners and fracture path.
PLATES = [
    ("""
.ffeeddd.
eedddddca
dcccddcca
cccbcccba
deddccbaa
cbbbbbbak
.aaakkka.
""", [(4,0),(4,1),(3,2),(3,3),(4,4),(4,5),(3,6)], [(5,3),(6,2)]),
    ("""
..eedee..
.fdddddea
edddcccca
cbbcccccb
cddccbbba
.bbbbaaaa
.aaakkk..
""", [(2,0),(3,1),(3,2),(4,3),(5,4),(4,5),(4,6)], [(2,3),(1,3)]),
    ("""
.edeeeed.
ddddedddc
dcddcccca
ccbbbbcba
.eddcccba
.bbbabbak
..aaakk..
""", [(6,0),(5,1),(4,2),(3,3),(3,4),(4,5),(4,6)], [(4,3),(5,4),(6,4)]),
    ("""
.feeeedd.
edddddcca
dcbcccdcb
cdedcccca
bccccbbba
abbbbaak.
.akkkaa..
""", [(2,0),(2,1),(3,2),(4,3),(3,4),(2,5),(2,6)], [(4,2),(5,2),(6,1)]),
]


def texture():
    frames = []
    dark, glint = rgb(COLORS["k"]), rgb(COLORS["g"])

    def tile(pixels):
        frames.append({(x + 2, y + 2): c for (x, y), c in pixels.items()})

    for rows, seam, branch in PLATES:
        art = sprite(rows.split(), COLORS)
        tile({p: c for p, c in art.items() if 2 <= p[0] <= 5 and 1 <= p[1] <= 3})
        tile({p: c for p, c in art.items() if 1 <= p[0] <= 6 and p[1] < 5})
        tile(art)
        split = art.copy()
        for x, y in seam + branch:
            if (x, y) in split:
                split[x, y] = dark
        for i in (1, 3):
            x, y = seam[i]
            if (x + 1, y) in art:
                split[x + 1, y] = glint
        tile(split)
        chips = {}
        for (x, y), color in art.items():
            delta = x - seam[y][0]
            if delta and (x, y) not in branch and 1 <= y <= 5:
                xx = x + (1 if delta > 0 else -1)
                yy = y + (1 if delta < 0 else -1)
                if 0 <= xx < 9 and abs(delta) < 4:
                    chips[xx, yy] = color
        tile(chips)
        tile({p: c for p, c in chips.items() if p[0] in (1, 2, 6, 7) and p[1] in (2, 3, 5)})
    return strip(frames, 12, 12)


UPDATE = (
    "v.birth=2.57-v.particle_lifetime;"
    "v.j=Math.clamp(Math.floor(v.birth*20-0.001),0,23);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.q=Math.mod(7*v.j,11)/10;"
    "v.time=v.t-(.105+.051*v.j);"
    "v.d=2.295-.051*v.j;"
    "v.lift=Math.clamp(v.time/.28,0,1);"
    "v.fall=Math.clamp((v.t-2.02)/.38,0,1);"
    "v.band=Math.floor(v.j/6);"
    "v.ang=60*v.j+30*Math.mod(v.band,2);"
    "v.width=v.band<2?0.33:0.51;"
    "v.x=(v.width+.28*(1-v.lift)+.43*v.fall)*Math.cos(v.ang);"
    "v.y=.14+v.lift*(.16+.28*v.band)*(1-v.fall*v.fall);"
    "v.z=(.24+.27*(1-v.lift)+.34*v.fall)*Math.sin(v.ang);"
    "v.turn=v.hand*(19*(1-v.lift)+68*v.fall);"
    "v.frame=v.lift<.27?0:(v.lift<.79?1:(v.t<1.84?2:(v.t<2.02?3:(v.fall<.68?4:5))));"
    "v.frame=v.frame+6*Math.mod(v.j+v.band,4);"
    "v.flip=v.hand;"
    "v.size=(v.time>=0&&v.time<v.d)?(.78+.15*v.q):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:slate_skin",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/slate_skin"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 1.223
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 72
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.57-v.emitter_age"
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
                    "texture_height": 288,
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
