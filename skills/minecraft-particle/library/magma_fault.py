"""Volcanic fault. Three vents erupt in order along a four-block forward lane."""
from PIL import Image, ImageDraw
from meridian import Cast, gate
from pixels import rgb

TAGS = ["burst","trail","glow"]
TECHNIQUE = "fault"
PREVIEW = dict(every=1.85, width=8.6, height=4, floor=0, front=0, body=True)
SECONDS = 3.7
P=[rgb(c) for c in ("fff4af","ffca37","ff7a16","e43b0b","8f2821","5b3132","302733","807073")]


def fissure(t,w,h):
    im=Image.new("RGBA",(w,h))
    p=ImageDraw.Draw(im)
    for i in range(w):
        age=t-i//6
        if not 0<=age<14:
            continue
        y=h//2+(0,1,2,1,-1,-2,-2,0)[(i//2)%8]
        for j in range(-3,4):
            if abs(j)>3-(age//5) or (age>10 and i%5<age-10):
                continue
            p.point((i,y+j),P[min(6,abs(j)*2+age//4)])
        if i%17<7 and age<9:
            side=1 if i%34<17 else -1
            p.line([(i,y),(i+4,y+side*(i%17+2))],P[4 if age>6 else 2])
    return im


def vent(t,w,h):
    im=Image.new("RGBA",(w,h))
    p=ImageDraw.Draw(im)
    for x,r,peak,lean,delay in ((4,3,15,-4,1),(9,4,23,-3,0),(14,5,33,2,0),(19,4,20,6,1),(23,2,11,4,0)):
        age=t-delay
        if not 0<=age<11:
            continue
        top=round(peak*min(1,(age+1)/4))
        low=round(peak*max(0,(age-4)/6))
        for j in range(low,top):
            u=j/peak
            mid=x+round(u*lean)+((j//5+x)%3-1)
            extent=round(r*(1-u*.82))
            for i in range(-extent,extent+1):
                n=(i*5+j*7+x)%11
                if age>5 and n<age-5:
                    continue
                shade=int(3*abs(i)/max(1,extent)+u*1.4)
                if n==2 and shade>0:
                    shade-=1
                p.point((mid+i,h-1-j),P[min(5,shade)])
        if age>1:
            a=x+lean
            b=h-peak-1+abs(age-5)
            p.rectangle((a-1,b,a+1,b+2),P[5])
            p.point((a-1,b),P[1])
            p.point((a,b+1),P[7])
    return im


cast=Cast("magma_fault",1.66,"v.s=.35+.20*v.j;")
cast.add(fissure,2.125,gate(.07,1.37,.01,.01),height=.75,flat=True,roll=90,z="(v.linked??0)?2.125:2.53",
         anim="(v.time-.07)*20",frames=26)
cast.add(vent,.875,"v.time>v.s&&v.time<v.s+.65?1:0",height=1.1875,count=3,
         y=1.19,z="((v.linked??0)?1.145:1.55)+1.28*v.j",angle="14-14*v.j",tilt=.15,anim="(v.time-v.s)*20",frames=13)
texture=cast.texture
PARTICLE=cast.ranged_file(4.25, {vent})
