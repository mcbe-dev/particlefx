"""Send a stream of leaves into a blooming flower at the moving recipient."""
from pixels import sprite, strip

TECHNIQUE = "siphon"
TAGS = ['magic', 'trail', 'glow']
PREVIEW = {'width': 6.2, 'height': 4, 'every': 2.15, 'body': True, 'floor': 0, 'focus_z': 2.2}
SECONDS = 4.3

COLORS = dict(d="1a443e", t="36804b", l="81c545", g="d2f573", p="fe8090", r="ab365e", w="fff3bc", y="ffa72b")


def texture():
    flower = sprite("""
......prp......
.....pwwpr.....
...pppwypprp...
..pwwpwyppwpr..
..ppwyywywppr..
...rpwyywppr...
....rpwppr.....
.....rprd......
.......t...llgd
..gl...t..lggtd
..lgl..t.lgltd.
...tll.tlltdd..
....ttltdd.....
......tt.......
.......d.......
""".split(), COLORS)
    frames = []
    for level in (10, 8, 5, 3, 0):
        frames.append({k:v for k,v in flower.items() if k[1]>=level})
    for rows in (["...lg","..lgl",".lglt","gllt.","tt..."],["..g..","..w..","gwwwg","..w..","..g.."]):
        frames.append({(x+5,y+5):c for (x,y),c in sprite(rows, COLORS).items()})
    return strip(frames, 15, 15)


UPDATE = (
    "v.live=v.linked??0;"
    "v.birth=(v.live?0.14:1.89)-v.particle_lifetime;"
    "v.t=(v.clock??0)+v.birth+v.particle_age;"
    "v.bloom=v.live?v.receiver:v.birth<0.09;"
    "v.seed=v.live?0.05+0.7*v.particle_random_1:v.birth;"
    "v.u=v.bloom?1:Math.clamp((v.t-v.seed)/0.89,0,1);"
    "v.h=v.bearing??(90+(v.yaw??0));"
    "v.r=0.42*Math.sin(v.u*180);"
    "v.a=360*v.u+180*Math.floor(v.particle_random_2*2);"
    "v.x=v.r*Math.cos(v.a);"
    "v.z=(v.distance??4.2)*v.u+(v.live?0:1.05*(1-v.u));"
    "v.y=(v.live?v.dy*v.u:1.39-0.16*v.u)+v.r*Math.sin(v.a)+0.24*Math.sin(180*v.u);"
    "v.age=v.t-0.74;"
    "v.phase=Math.floor(Math.min(v.age*10,(1.87-v.t)*14));"
    "v.show=v.bloom?(v.phase>=0):(v.u>0&&v.u<1);"
    "v.tile=v.bloom?Math.clamp(v.phase,0,4):(v.particle_random_4<0.72?5:6);"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:verdant_gift",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/verdant_gift"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": "(v.linked??0)?0.06:0.75"
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": "(v.linked??0)?(v.receiver?20:360):60",
                "max_particles": 55
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "((v.linked??0)?0.14:1.89)-v.emitter_age"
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
                "rotation": "v.bloom?4*Math.sin(480*v.t):v.a"
            },
            "minecraft:particle_appearance_billboard": {
                "size": [
                    "0.46875*v.show",
                    "0.46875*v.show"
                ],
                "facing_camera_mode": "lookat_xyz",
                "uv": {
                    "texture_width": 15,
                    "texture_height": 105,
                    "uv": [
                        0,
                        "15*(v.tile)"
                    ],
                    "uv_size": [
                        15,
                        15
                    ]
                }
            }
        }
    }
}
