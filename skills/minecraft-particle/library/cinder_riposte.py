"""Cinder double cut. Strike the front arc on ticks 6 and 13 from the wielder's feet."""
import math
from PIL import Image
from meridian import Cast, gate
from pixels import rgb

TAGS = ["trail","glow","burst"]
PREVIEW = dict(every=1.35, width=4.45, height=3.1, floor=0, body=True, front=0)
SECONDS = 2.7
HEAT = [rgb(c) for c in ("fffde6","fff3ad","ffca53","ff8b2e","ee4b1c","ac2725","782039")]


def cut(reverse):
    def frame(t,w,h):
        im = Image.new("RGBA",(w,h))
        head = min(87,-85+t*29)
        tail = max(-85,-85+(t-3)*24)
        for j in range(h):
            for i in range(w):
                dx,dz = i-(w-1)/2,j-(h-1)/2
                a=math.degrees(math.atan2(-dx if reverse else dx,dz))
                d= w*.44-math.hypot(dx,dz)
                taper=min(1,(head-a)/28,(a-tail)/45)
                if taper<=0:
                    continue
                fang = int((a+91)%23)
                depth = (7 if reverse else 6)*taper
                if 0<=d<depth:
                    im.putpixel((i,j),HEAT[min(6,int(d))])
                elif depth<=d<depth+taper*max(0,4-fang*.28) and fang<12:
                    im.putpixel((i,j),HEAT[4 if d<depth+2 else 5])
                elif 9<d<10.6 and -60<a<54 and taper>.42:
                    im.putpixel((i,j),HEAT[2])
                elif -2.5<d<-1.3 and taper>.5 and fang<5:
                    im.putpixel((i,j),HEAT[1])
        return im
    return frame


cast=Cast("cinder_riposte",1.12)
for reverse,start,angle in [(False,.10,-48),(True,.45,43)]:
    cast.add(cut(reverse),1.75,gate(start,start+.55,.01,.01),
             y=1.39 if not reverse else 1.48,angle=angle,roll=angle,tilt=2.6,
             frames=11,anim=f"(v.time-{start})*20")
texture=cast.texture
PARTICLE=cast.file()
