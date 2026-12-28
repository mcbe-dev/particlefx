"""Six alternating cuts strike a short area ahead, ending in a gold-edged cleave. Cast from the feet."""
from pixels import sprite, strip

TAGS = ['burst', 'trail']
PREVIEW = {'width': 5.6, 'height': 4.2, 'every': 1.69, 'body': True, 'floor': 0, 'focus_z': 1.45}
SECONDS = 3.38

from pixels import rgb

EDGE = ["781c38","c52f3b","ff5741","ffa04e","fff0bf","ffffff"]


def texture():
    frames = []
    for heavy in (False,True):
        for stage in range(8):
            frame = {}
            for x in range(64):
                u = x/63
                if u>min(1,(stage+1)*0.35) or u<max(0,(stage-3)*0.22):
                    continue
                arc = round(9+6*(2*u-1)**2)
                width = round((1-abs(2*u-1)**1.6)*(7 if heavy else 4))
                for j in range(width+1):
                    c = 5 if j==0 else 4 if j==1 else max(1,4-j//2)
                    if stage>4 and (x+j*3)%7<stage-4: continue
                    frame[x,arc+j]=rgb(EDGE[max(0,c-max(0,stage-4))])
                if 0.13<u<0.77 and x%13 not in (0,1,2):
                    frame[x,arc+width+3]=rgb(EDGE[3 if heavy else 1])
            if 1<=stage<=6:
                for j in range(20):
                    for r in range(1,4 if j%3==0 else 2):
                        x=32+((7*j)%17-8)*(stage+r)//3
                        y=13+((j*5)%13-6)*(stage+r)//3
                        if 0<x<63 and 0<y<27:
                            frame[x,y]=rgb(EDGE[4-j%3])
                if stage<4:
                    for k in range(-8,9):
                        for h in range(-4,5):
                            if abs(k)+abs(h)*3<=8:
                                frame[32+h,12+k]=rgb(EDGE[5 if abs(k)+abs(h)<5 else 3])
            frames.append(frame)
    return strip(frames,64,28)


UPDATE = (
    "v.birth=1.53-v.particle_lifetime;"
    "v.i=Math.max(0,Math.floor(v.birth*20-0.001));"
    "v.j=Math.floor(v.i/2);"
    "v.face=1-2*Math.mod(v.i,2);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    ""
    "v.flip=1-2*Math.mod(v.j,2);"
    "v.heavy=v.j==5;"
    "v.age=v.t-0.22-0.13*v.j-(v.heavy?0.23:0);"
    "v.show=v.j<6&&v.age>=0&&v.age<(v.heavy?0.39:0.25);"
    "v.tile=Math.clamp(Math.floor(v.age*(v.heavy?20:32)),0,7)+(v.heavy?8:0);"
    "v.rot=v.heavy?14:v.flip*(36+Math.mod(v.j*11,27));"
    "v.axis=v.h-90+v.flip*(v.heavy?12:24);"
    "v.x=0.075*v.flip;"
    "v.z=1.53+0.085*v.j;"
    "v.y=1.28+0.1*Math.mod(v.j,3);"
    "v.factor=v.show*(v.heavy?1:0.73);"
    "v.x=v.x*.55;"
    "v.y=1.68+(v.y-1.68)*.55;"
    "v.z=v.z*.55;"
    "v.factor=v.factor*.55;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:scarlet_flurry",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/scarlet_flurry"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.64
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 20,
                "max_particles": 12
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "1.53-v.emitter_age"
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
                "rotation": "v.face*v.rot"
            },
            "minecraft:particle_appearance_billboard": {
                "size": [
                    "2*v.factor",
                    "0.875*v.factor"
                ],
                "facing_camera_mode": "direction_z",
                "direction": {
                    "mode": "custom",
                    "custom_direction": [
                        "-v.face*Math.sin(v.axis)",
                        0,
                        "v.face*Math.cos(v.axis)"
                    ]
                },
                "uv": {
                    "texture_width": 64,
                    "texture_height": 448,
                    "uv": [
                        "v.face*v.flip<0?64:0",
                        "28*v.tile"
                    ],
                    "uv_size": [
                        "64*v.face*v.flip",
                        28
                    ]
                }
            }
        }
    }
}
