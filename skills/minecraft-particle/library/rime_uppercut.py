"""Rime uppercut. An ice edge hooks upwards at tick 8, lifting targets within 1.8 blocks."""
import math
from PIL import Image
from meridian import Cast, gate
from pixels import rgb

TAGS=["trail","burst","magic"]
PREVIEW=dict(every=1.55,width=4.35,height=3.8,floor=0,body=True,front=0)
SECONDS=3.1
ICE=[rgb(c) for c in ("f6ffff","c9fbff","79e4ff","4caaef","4264bd","413583")]


def hook(t,w,h):
    im=Image.new("RGBA",(w,h))
    head=min(70,-65+t*16)
    tail=max(-65,-65+(t-4)*15)
    for i in range(w):
        for j in range(h):
            z,y=i-(w-1)/2,(h-1)/2-j
            angle=math.degrees(math.atan2(y,z))
            strength=min(1,(head-angle)/22,(angle-tail)/36)
            if strength<=0:
                continue
            depth=23-math.hypot(z,y)
            tooth=max(0,6-(angle+72)%26*.45)
            if 0<=depth<(5+tooth)*strength:
                im.putpixel((i,j),ICE[min(5,int(depth*.83))])
            elif 11<depth<12.5 and -42<angle<42 and strength>.6:
                im.putpixel((i,j),ICE[2])
    return im


def splinter(t,w,h):
    im=Image.new("RGBA",(w,h))
    # A chipped facet separates from the leading edge and erodes at the base.
    for j,row in enumerate(("...w.","..wf.","..wa.",".wfab",".wfad","wfaad","wacdd",".acd.",".bd..","..d..")):
        for i,c in enumerate(row):
            if c!="." and j<3+t*3 and j<10-max(0,t-5)*2+(i%2):
                im.putpixel((i,j),ICE["wfabcd".index(c)])
    return im


cast=Cast("rime_uppercut",1.32,
          "v.u=Math.clamp((v.time-.44)*1.6,0,1);v.side=v.j-2;")
cast.add(hook,1.625,gate(.15,.85,.01,.01),x=-.16,y=1.29,z=.13,angle=90,tilt=-.88,
         anim="(v.time-.15)*20",frames=14)
cast.add(splinter,.15625,gate(.44,1.11,.08,.08),height=.3125,count=5,
         x="v.side*(.18+.32*v.u)",z="1.52+.35*v.u+.26*Math.mod(v.j,2)",
         y=".86+(2.1-.32*Math.abs(v.side))*v.u*(2-v.u)",
         roll="-v.side*(7+58*v.u)",anim="v.u*12",frames=13)
texture=cast.texture
PARTICLE=cast.file()
