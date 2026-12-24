"""유체 시야 · 눈동자가 떠나가며 먼 곳의 시야가 열립니다."""
from pixels import sprite
from PIL import Image

TAGS = ['icon', 'trail']
PREVIEW = {'width': 6.8, 'height': 4.45, 'focus_z': 2.205, 'body': True, 'floor': 0, 'every': 2.05}
SECONDS = 4.1
LAYERS = [
    # eye
    (18, 21, 'grow', {'k': '211336', 'a': '402360', 'b': '694097', 'c': 'a660ed', 'd': 'd19bff', 'e': 'ffc8ff', 'f': 'fff5ff', 'w': 'ffffff'}, """
....aaaaa....
..bbddeddbb..
.ceewabaweec.
defwcakawwfed
.cewwakawwec.
..bddbcddbb..
....aaaaa....
"""),
    # reticle
    (10, 10, 'grow', {'b': '694097', 'c': 'a660ed', 'e': 'ffc8ff', 'f': 'fff5ff'}, """
.............ff..............
.............ff..............
.............ff..............
.............ff..............
.............ff..............
..........bbbffbbbb..........
........bbeebffeeeebb........
.......bbee..ff...bbbb.......
......bbe....ff.....ebb......
......bb.....ffccc...eb......
.....beb..c.......c..eeb.....
.....be..c............eb.....
.....be..c............bb.....
ffffffffff...ff.......bb.....
ffffffffff...ff....ffffffffff
.....bb............ffffffffff
.....bb............c..eb.....
.....be............c..eb.....
.....bee..c.......c..beb.....
......be...cccff.....bb......
......bbe.....ff....ebb......
.......bbbb...ff..eebb.......
........bbeeeeffbeebb........
..........bbbbffbbb..........
..............ff.............
..............ff.............
..............ff.............
..............ff.............
..............ff.............
"""),
    # dot
    (23, 23, 'grow', {'b': '694097', 'c': 'a660ed', 'd': 'd19bff', 'e': 'ffc8ff'}, """
ed
cb
"""),
]


def texture():
    atlas = Image.new("RGBA", (48*len(LAYERS), 288))
    for col, (left, top, mode, colors, rows) in enumerate(LAYERS):
        art = sprite(rows.split(), colors)
        w, h = max(x for x,y in art)+1, max(y for x,y in art)+1
        for (x,y), color in art.items():
            noise = ((x*13 + y*17 + x*y*7) % 23)/23
            phase = {"grow": (h-y)/h, "sweep": x/w, "fall": y/h,
                     "spark": noise, "flash": 0,
                     "pulse": ((x/w-.5)**2+(y/h-.5)**2)**.5 * 1.45}[mode]
            for f in range(6):
                if f<2 and phase > (0.4,0.76)[f]:
                    continue
                if f>2 and (phase if mode=="sweep" else noise) < (0.19,0.49,0.81)[f-3]:
                    continue
                atlas.putpixel((48*col+left+x,48*f+top+y),color)
    return atlas


UPDATE = (
    "v.birth=1.88-v.particle_lifetime;"
    "v.id=Math.max(0,Math.floor(v.birth*30-0.74));"
    "v.slot=v.birth<=0.101?0:(v.birth<=0.201?1:Math.min(10,2+Math.floor((v.birth-0.201)*30)));"
    "v.role=v.slot<1?0:v.slot<2?1:v.slot<11?2:2;"
    "v.j=v.slot-(v.role==0?(0):(v.role==1?(1):(2)));"
    "v.side=1-2*Math.mod(v.id,2);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.count=v.role==0?(1):(v.role==1?(1):(9));"
    "v.q=v.j/Math.max(1,v.count-1);"
    "v.a=360*v.j/v.count;"
    "v.t=v.birth+v.particle_age;"
    "v.time=v.t-(v.role==0?(0.1):(v.role==1?(0.82):(0.23)))-v.j*(v.role==0?(0):(v.role==1?(0):(0.03333)));"
    "v.duration=v.role==0?(1.7):(v.role==1?(1):(0.73));"
    "v.u=Math.clamp(v.time/v.duration,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.show=v.time>=0&&v.time<v.duration;"
    "v.h=90+(v.yaw??0);"
    "v.x=v.role==0?(0.54*Math.sin(240*v.u)):(v.role==1?(-0.42):(0.54*Math.sin(v.q*160)));"
    "v.y=v.role==0?(1.35+0.7*v.s):(v.role==1?(1.48):(1.36+0.7*v.q));"
    "v.z=v.role==0?(0.68+3.82*v.e):(v.role==1?(4.52):(0.71+3.29*v.q));"
    "v.turn=v.role==0?(6*Math.sin(360*v.u)):(v.role==1?(-50*v.u):(0));"
    "v.size=v.show*(v.role==0?(1.37):(v.role==1?(1.26):(1)));"
    "v.flip=1;"
    "v.frame=v.u<0.09?0:(v.u<0.18?1:(v.u<0.71?2:(v.u<0.82?3:(v.u<0.92?4:5))));"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:remote_eye",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/remote_eye"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.525
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 31
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.88-v.emitter_age"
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
                    "1.5*v.size",
                    "1.5*v.size"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 144,
                    "texture_height": 288,
                    "uv": [
                        "48*v.role+(v.flip<0?48:0)",
                        "48*v.frame"
                    ],
                    "uv_size": [
                        "48*v.flip",
                        48
                    ]
                }
            }
        }
    }
}
