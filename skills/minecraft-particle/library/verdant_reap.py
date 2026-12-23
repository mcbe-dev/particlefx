"""Reaping sweep followed by three motes drawn back to the caster. Feet origin, yaw in degrees."""
import math
from PIL import Image
from meridian import Cast, gate
from pixels import rgb

TAGS = ["trail", "magic", "glow"]
PREVIEW = dict(every=1.95, width=4.8, height=3.1, floor=0, body=True, front=0)
SECONDS = 3.9
MINT = [rgb(c) for c in ("ffffd4", "dfff84", "92f752", "28d672", "0e9366", "18515a")]


def sweep(t,w,h):
    im = Image.new("RGBA",(w,h))
    head = min(154,-115+t*24)
    tail = max(-115,-115+(t-5)*24)
    for i in range(w):
        for j in range(h):
            x,z = i-(w-1)/2,j-(h-1)/2
            a = math.degrees(math.atan2(x,z))
            if not tail<a<head:
                continue
            d = 28-math.hypot(x,z)
            power = min(1,(a-tail)/65,(head-a)/22)
            # A curved tip turns in toward the caster, with a nicked inner bevel.
            lip = max(0,9-(head-a)*.53)
            width = (6+max(0,4-abs((a+120)%31-6)*.7))*power
            if lip<=d<lip+width:
                im.putpixel((i,j),MINT[min(5,int(d-lip))])
            elif 11<d<13 and power>.7 and (a+110)%45<28:
                im.putpixel((i,j),MINT[3])
            elif -2<d<-1 and (a+100)%38<18 and power>.45:
                im.putpixel((i,j),MINT[1])
    return im



# After the slash the same three roles carry the returning lights. Particle
# events inherit world positions, so only the parent needs the cast yaw.
cast=Cast("verdant_reap",1.85,
          "v.u=Math.clamp((v.particle_age-.94)/.6,0,1);v.side=v.slot-1;")
cast.add(sweep,1.9375,gate(.1,.96,.01,.01),y=1.42,angle=-48,roll=-48,tilt=2.75,
         anim="(v.time-.1)*20",frames=17)
cast.add(lambda t,w,h: Image.new("RGBA",(w,h)),.0625,0,flat=True)
for _, layer in cast.layers:
    for axis, value in zip(("px","py","pz"), (
        "v.side*(1.12-.89*v.u)+.23*Math.sin(360*v.u+120*v.slot)",
        "1.02+.39*Math.sin(180*v.u)+.13*v.slot",
        "1.73-1.16*v.u*v.u")):
        layer[axis]=f"v.particle_age<.91?({layer[axis]}):({value})"
    layer["phase"]=f"v.particle_age<.91?({layer['phase']}):0"
texture=cast.texture
PARTICLE=cast.file()
effect=PARTICLE["particle_effect"]
effect["events"]={"light":{"particle_effect":{"effect":"mcfx:verdant_return","type":"emitter"}}}
effect["components"]["minecraft:particle_lifetime_events"]={
    "timeline":{f"{.94+i*.05:.2f}":"light" for i in range(13)}}
