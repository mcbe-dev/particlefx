"""Short camera-facing light at a world position supplied by Verdant Reap."""
from PIL import Image
from pixels import rgb

INTERNAL = True
TAGS = ["trail", "magic", "glow"]
PREVIEW = dict(every=1.6, width=4.8, height=3.1, floor=0, body=True, front=0)
SECONDS = 3.2
MINT = [rgb(c) for c in ("ffffd4", "dfff84", "92f752", "28d672", "0e9366", "18515a")]


def mote(t,w,h):
    im=Image.new("RGBA",(w,h))
    for j,row in enumerate(("....3..","...23..",".4.134.",".32124.","3200134","3100124",".32134.","..344..")):
        for i,c in enumerate(row):
            if c!="." and abs(i-3)+abs(j-4)<=min(t+1,10-t):
                im.putpixel((i,j),MINT[int(c)])
    return im



def texture():
    return mote(5,7,8)

PARTICLE={"format_version":"1.10.0","particle_effect":{
    "description":{"identifier":"mcfx:verdant_return","basic_render_parameters":{
        "material":"particles_alpha","texture":"textures/particle/mcfx/verdant_return"}},
    "components":{
        "minecraft:emitter_lifetime_once":{"active_time":.15},
        "minecraft:emitter_rate_instant":{"num_particles":1},
        "minecraft:emitter_shape_point":{},
        "minecraft:particle_lifetime_expression":{"max_lifetime":.085},
        "minecraft:particle_appearance_billboard":{
            "size":[.21875,.25],"facing_camera_mode":"lookat_xyz",
            "uv":{"texture_width":7,"texture_height":8,"uv":[0,0],"uv_size":[7,8]}}
    }}}
