"""Two snaps across a one-block gap. Bind halfway between terminals on the local X axis."""
from PIL import Image
from meridian import Cast, gate
from pixels import rgb

TAGS = ["glow", "burst"]
PREVIEW = dict(every=1.5, width=2.0, height=1.45, floor=.55, body=False)
SECONDS = 3
PATHS = [
    "44554433344454444", "44555665433323444", "44434555543223444",
    "44334455544433444", "44444444444444444", "44444444444444444",
    "44433345444433444", "44332212345566544", "44433223445555444",
    "44443344455444444", "44444444444444444",
]


def draw(t,w,h):
    im=Image.new("RGBA",(w,h))
    for x,s in enumerate(PATHS[t]):
        y=int(s)
        if t in (0,6) and 3 < x < 13 or t in (4,5,10) and 0 < x < 16:
            continue
        if t in (1,2,7,8):
            im.putpixel((x,y+1),rgb("8750ed"))
            if x%4!=2:
                im.putpixel((x,y-1),rgb("6daeff"))
        im.putpixel((x,y),rgb("f7ffff" if t in (1,2,7,8) else "9c93ff"))
    for x in (1,15):
        if t in (0,1,6,7):
            for y in (2,3,5,6):
                im.putpixel((x,y),rgb("c8edff" if y in (3,5) else "9978ef"))
    return im


cast=Cast("coil_arc",.76)
cast.add(draw,17/32,gate(.1,.65,.01,.01),height=9/32,y=0,anim="(v.time-.1)*20",frames=11)
texture=cast.texture
PARTICLE=cast.file()
PARTICLE["particle_effect"]["components"]["minecraft:emitter_local_space"]={"position":True,"rotation":True}
