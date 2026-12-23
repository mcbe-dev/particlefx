"""Thunder skewer. A spear discharges down a four-block lane on ticks 5, 7 and 9."""
from PIL import Image, ImageDraw
from pixels import rgb
from meridian import Cast,gate

TAGS=["trail","glow","burst"]
PREVIEW=dict(every=1.5,width=7.6,height=3.5,floor=0,body=True,front=0)
SECONDS=3.0
V=[rgb(x) for x in ("fffaff","ebe2ff","c89bff","9454e6","533690","fcdf78")]


def spear(t,w,h):
    im=Image.new("RGBA",(w,h))
    p=ImageDraw.Draw(im)
    tip=min(w-1,4+t*11)
    tail=max(0,(t-6)*10)
    if tail>=tip:
        return im
    y=h//2
    for i in range(tail,tip+1):
        d=tip-i
        r=min(d//2,4,max(0,13-d)) if d<=13 else 1
        for j in range(-r,r+1):
            p.point((i,y+j),V[min(4,abs(j))])
        if d==12:
            p.line([(i,y-3),(i,y+3)],V[5])
    for side in (-1,1):
        for a in range(-12,w,19):
            x=a+(t*3)%19
            for k in range(14):
                if tail<=x+k<tip-9 and k<10:
                    j=3+(k//3 if k<7 else (14-k)//2)
                    p.point((x+k,y+side*j),V[1 if k<7 else 3])
    return im


def discharge(t,w,h):
    im=Image.new("RGBA",(w,h))
    p=ImageDraw.Draw(im)
    for n,(dx,dy) in enumerate(((9,4),(4,11),(-6,10),(-10,1),(-5,-7),(5,-11))):
        start=max(0,t-2)
        end=min(6,2*t+1)
        pts=[]
        for step in range(start,end+1):
            off=(0,0,1,-1,-1,0,0)[step]*(-1 if n%2 else 1)
            pts.append((w//2+round(dx*step/6)+off,h//2+round(dy*step/6)))
        if len(pts)>1:
            p.line(pts,V[3],width=3 if t<4 else 1)
            p.line(pts,V[0 if t<3 else 2])
        elif pts:
            p.point(pts[0],V[5])
    return im


cast=Cast("thunder_skewer",1.25,"v.s=.25+.1*v.j;")
for angle,tilt in ((90,.42),(90,-1.9)):
    cast.add(spear,1.875,gate(.15,.84,.01,.01),height=.5,z=2.38,y=1.34,angle=angle,tilt=tilt,
             frames=14,anim="(v.time-.15)*20")
cast.add(discharge,.75,"v.time>=v.s&&v.time<v.s+.45?1:0",count=3,y=1.34,z="1.55+1.25*v.j",
         roll="v.j*44",anim="(v.time-v.s)*20",frames=9)
texture=cast.texture
PARTICLE=cast.file()
