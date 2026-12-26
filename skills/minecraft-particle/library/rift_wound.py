"""균열 상흔 · 적중 위치에 가느다란 틈이 벌어지고, 파편을 끌어들이며 닫힙니다."""
from pixels import sprite
from PIL import Image

TAGS = ['magic', 'glow']
PREVIEW = {'width': 4.7, 'height': 4.45, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 1.53}
SECONDS = 3.06
LAYERS = [
    # slit
    (22, 7, 'grow', {'k': '211336', 'a': '402360', 'b': '694097', 'c': 'a660ed', 'd': 'd19bff', 'e': 'ffc8ff', 'f': 'fff5ff'}, """
....f.
....d.
...de.
...fb.
...ec.
...dc.
..dfa.
..efc.
.debc.
.ebkc.
.cbkcd
.dakc.
.dbkac
dekkad
edkkab
dckkac
dbkkbc
dakkae
dakkbe
cbkked
cbkkee
dbkcdc
ebkcc.
.dked.
.dbec.
.dbc..
.ced..
.bd...
.cd...
.ec...
.d....
bc....
d.....
e.....
"""),
    # chip
    (23, 23, 'pulse', {'b': '694097', 'c': 'a660ed', 'd': 'd19bff', 'e': 'ffc8ff'}, """
.ed
ecb
.b.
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
                if mode!="flash" and f>2 and (phase if mode=="sweep" else noise) < (0.19,0.49,0.81)[f-3]:
                    continue
                atlas.putpixel((48*col+left+x,48*f+top+y),color)
    return atlas


UPDATE = (
    "v.birth=1.365-v.particle_lifetime;"
    "v.id=Math.max(0,Math.floor(v.birth*20-0.001));"
    "v.slot=Math.floor(v.id/1);"
    "v.role=v.slot<1?0:v.slot<10?1:1;"
    "v.j=v.slot-(v.role==0?(0):(1));"
    "v.side=1-2*Math.mod(v.id,2);"
    "v.hand=1-2*Math.mod(v.j,2);"
    "v.count=v.role==0?(1):(9);"
    "v.q=v.j/Math.max(1,v.count-1);"
    "v.a=360*v.j/v.count;"
    "v.t=v.birth+v.particle_age;"
    "v.time=v.t-(v.role==0?(0.08):(0.181))-v.j*(v.role==0?(0):(0.043));"
    "v.duration=v.role==0?(1.12):(0.78);"
    "v.u=Math.clamp(v.time/v.duration,0,1);"
    "v.s=Math.sin(180*v.u);"
    "v.e=1-(1-v.u)*(1-v.u);"
    "v.show=v.time>=0&&v.time<v.duration;"
    "v.h=90+(v.yaw??0);"
    "v.x=v.role==0?(0):(v.hand*(.15+.59*(1-v.u)));"
    "v.y=v.role==0?(1.16):(.52+.15*v.j+.19*v.s);"
    "v.z=v.role==0?(0):(.13*Math.sin(v.a));"
    "v.turn=v.role==0?(-18):(v.hand*180*v.u);"
    "v.size=v.show*(0.95);"
    "v.flip=1;"
    "v.frame=v.u<0.09?0:(v.u<0.18?1:(v.u<0.71?2:(v.u<0.82?3:(v.u<0.92?4:5))));"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:rift_wound",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/rift_wound"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.521
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 60,
                "max_particles": 30
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.365-v.emitter_age"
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
                    "texture_width": 96,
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
