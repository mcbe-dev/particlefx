"""Five jade blades fan out and tip forward into a single marked point. Cast from the feet."""
from pixels import sprite, strip

TAGS = ['magic', 'trail', 'burst']
PREVIEW = {'width': 7.5, 'height': 5, 'every': 2.16, 'body': True, 'floor': 0, 'focus_z': 2.85}
SECONDS = 4.32

JADE = dict(k="173435",s="166061",m="22aa89",b="70f6af",w="efffd8",
            t="814832",g="f8b547",d="ffe594")


def texture():
    sword = sprite("""
......w......
.....bwm.....
.....bwm.....
....sbwms....
....sbwms....
....sbwms....
....sbwms....
....sbwms....
....sbwms....
....mbbms....
....mbwms....
....msbss....
....mbwms....
....sbwms....
..g.sbmms.g..
..dgsmwmsgd..
...gdgdgdg...
....tgmg t....
.....ktk.....
.....kgk.....
.....ktk.....
.....kgk.....
......m......
......b......
""".replace(' ','').split(), JADE)
    frames = []
    for stage in range(5):
        frame = {(x+2, y+3):c for (x,y),c in sword.items() if y>=14-stage*5}
        if stage==4:
            for y in range(25,40):
                frame[8,y]=sword[6,0] if y<30 else sword[5,2]
                if y<35:
                    frame[7,y]=frame[9,y]=sword[7,2]
                if y%4 and y<36:
                    frame[5,y+2]=frame[11,y+2]=sword[6,1]
        frames.append(frame)
    for r in (4,8,6,3):
        flash = {}
        for x in range(-r,r+1):
            for y in range(-r,r+1):
                if abs(x)*abs(y)<r*0.62 and abs(x)+abs(y)<=r:
                    flash[x+8,y+14]=sword[6,0] if abs(x)+abs(y)<r*0.64 else sword[5,2]
                if r>=6 and abs(x)==abs(y) and 3<=abs(x)<r:
                    flash[x+8,y+14]=sword[2,14]
        frames.append(flash)
    return strip(frames,17,41)


UPDATE = (
    "v.birth=2.02-v.particle_lifetime;"
    "v.i=Math.max(0,Math.floor(v.birth*20-0.001));"
    "v.j=Math.floor(v.i/2);"
    "v.face=1-2*Math.mod(v.i,2);"
    "v.t=v.birth+v.particle_age;"
    "v.h=90+(v.yaw??0);"
    ""
    "v.hand=v.j-2;"
    "v.a=v.hand*31;"
    "v.lane=1.04*Math.sin(v.a);"
    "v.rise=0.23+0.74*Math.cos(v.a);"
    "v.age=v.t-0.11-0.1*v.j;"
    "v.cast=v.t-1.03-0.085*v.j;"
    "v.turn=Math.clamp((v.cast+0.23)/0.23,0,1);"
    "v.u=Math.clamp(v.cast/0.37,0,1);"
    "v.travel=v.u*(0.61+0.39*v.u);"
    "v.hit=v.cast>=0.37;"
    "v.tilt=-v.a*(1-v.turn)+v.turn*(90+v.rise*14);"
    "v.axis=v.hit?v.h-90:v.h-90+(98-v.hand*10)*v.turn;"
    "v.rot=v.hit?35*v.hand:-v.tilt;"
    "v.forward=1.58+4.56*v.travel;"
    "v.up=1.02+v.rise*(1-v.travel)+0.09*Math.sin(180*v.turn);"
    "v.x=v.lane*(1-v.travel)-(v.hit?0:0.375*Math.sin(v.tilt)*Math.sin(v.axis-v.h));"
    "v.z=v.forward-(v.hit?0:0.375*Math.sin(v.tilt)*Math.cos(v.axis-v.h));"
    "v.y=v.up-(v.hit?0.375*Math.cos(v.rot):0.375*Math.cos(v.tilt));"
    "v.show=v.j<5&&v.age>=0&&v.cast<0.56;"
    "v.tile=v.hit?5+Math.min(3,Math.floor((v.cast-0.37)*20)):(v.cast>=0?4:Math.clamp(Math.floor(v.age*21),0,3));"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:jade_fan",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/jade_fan"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.54
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_steady": {
                "spawn_rate": 20,
                "max_particles": 10
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": "2.02-v.emitter_age"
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
                    "0.53125*v.show",
                    "1.28125*v.show"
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
                    "texture_width": 17,
                    "texture_height": 369,
                    "uv": [
                        0,
                        "41*(v.tile)"
                    ],
                    "uv_size": [
                        17,
                        41
                    ]
                }
            }
        }
    }
}
