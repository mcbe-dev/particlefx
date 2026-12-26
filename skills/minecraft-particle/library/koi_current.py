"""비단잉어 물길 · 붉은 잉어와 먹빛 잉어가 발밑을 돌며 꼬리 뒤로 잔물결을 남깁니다."""
from pixels import sprite, strip

TAGS = ['creature', 'orbit']
PREVIEW = {'width': 3.95, 'height': 3.85, 'focus_z': 0.0, 'body': False, 'floor': 0, 'every': 2.67}
SECONDS = 5.34
COLORS = {'k': '1e2842', 'a': '404e66', 'b': '9c332a', 'c': 'e84e28', 'd': 'ff923c', 'e': 'ffe2b7', 'f': 'fffdec', 'g': '397eb0', 'x': '87e4ed'}

from math import sin, cos, pi

def pond(frame):
    rows=[['.']*40 for _ in range(40)]
    def put(x,y,k):
        x,y=round(x),round(y)
        if 0<=x<40 and 0<=y<40:rows[y][x]=k
    def polar(a,r,k):
        put(19.5+r*cos(a),19.5+r*sin(a),k)
    t=frame/39
    for side in (0,1):
        a=side*pi+t*5.4
        r=11+1.8*sin(2*pi*t)
        for j in range(30):
            theta=a-.43-j*.042
            if j<frame*3 and j>(frame-34)*5:
                if j<16 or j%5!=0:polar(theta,r-1.7,'x' if j<7 else 'g')
                if 2<j<25 and j%8:polar(theta,r+2.3,'g' if j>8 else 'x')
        fish=['......eee.....','.....dffed....','....dfccffd...','....cfkcfec...','...edcccedf...','..efdeeeefe...','.....ffcce....','.....decd.....','.....cffd.....','......dd......']
        if side:fish=[s.translate(str.maketrans('cdef','akfe')) for s in fish]
        tail=1 if frame%6<3 else -1
        fish+=['.'*(6+tail)+'ed','.'*(5+tail)+'cfe','.'*(4+tail)+'cc.dd'] if not side else ['.'*(6+tail)+'fa','.'*(5+tail)+'efa','.'*(4+tail)+'ea.aa']
        # Inverse sample at the tangent, keeping the head ahead of the trailing ripples.
        for y in range(40):
            for x in range(40):
                dx=x-19.5;dy=y-19.5
                i=round(dx*cos(a)+dy*sin(a)-r+6.5)
                j=round(dx*sin(a)-dy*cos(a)+5.5)
                if 0<=j<len(fish) and 0<=i<len(fish[j]) and j<frame*3+2 and j>=(frame-35)*3:
                    if fish[j][i]!='.':put(x,y,fish[j][i])
    return '/'.join(''.join(row) for row in rows)

def texture():
    frames=[]
    for i in range(40):
        art=sprite(pond(i).split('/'),COLORS)
        frames.append({(x+1,y+1):c for (x,y),c in art.items()})
    return strip(frames,42,42)


UPDATE = (
    "v.t=v.particle_age;"
    "v.h=90+(v.yaw??0);"
    "v.time=v.t-(0);"
    "v.d=2.36;"
    "v.u=Math.clamp(v.time/v.d,0,1);"
    "v.x=0;"
    "v.y=0.035;"
    "v.z=0;"
    "v.turn=0;"
    "v.frame=Math.min(39,Math.floor(40*v.u));"
    "v.flip=1;"
    "v.size=(v.time>=0&&v.time<v.d)?(1):0;"
)

PARTICLE = {
    "format_version": "1.10.0",
    "particle_effect": {
        "description": {
            "identifier": "mcfx:koi_current",
            "basic_render_parameters": {
                "material": "particles_alpha",
                "texture": "textures/particle/mcfx/koi_current"
            }
        },
        "components": {
            "minecraft:emitter_lifetime_once": {
                "active_time": 0.073
            },
            "minecraft:emitter_shape_point": {},
            "minecraft:emitter_rate_instant": {
                "num_particles": 1
            },
            "minecraft:particle_lifetime_expression": {
                "max_lifetime": 2.53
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
                    "1.3125*v.size",
                    "1.3125*v.size"
                ],
                "facing_camera_mode": "direction_z",
                "uv": {
                    "texture_width": 42,
                    "texture_height": 1680,
                    "uv": [
                        "v.flip<0?42:0",
                        "42*v.frame"
                    ],
                    "uv_size": [
                        "42*v.flip",
                        42
                    ]
                },
                "direction": {
                    "mode": "custom",
                    "custom_direction": [
                        0,
                        -1,
                        0
                    ]
                }
            }
        }
    }
}
