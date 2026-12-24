"""Dusk chakram. A spinning star blade cuts outward and curves back to the opposite hand."""
from PIL import Image, ImageDraw
from meridian import Cast, gate
from pixels import rgb

TAGS=["trail","glow","magic"]
TECHNIQUE = "ground"
PREVIEW=dict(every=1.92,width=8.45,height=3.35,floor=0,front=0,body=True)
SECONDS=3.84
P=[rgb(c) for c in ("fff6fa","ffb8db","fd598f","b73175","602d73","372449","ffc74f")]


def blade(t,w,h):
    im=Image.new("RGBA",(w,h))
    p=ImageDraw.Draw(im)
    for k in range(4):
        def points(path):
            result=[]
            for i,j in path:
                for _ in range(k):
                    i,j=-j,i
                result.append((10+i,10+j))
            return result
        p.polygon(points([(0,-9),(6,-7),(9,-8),(5,-3),(1,-2),(-3,-4)]),P[4])
        p.polygon(points([(0,-9),(6,-7),(9,-8),(4,-5),(-2,-5)]),P[2])
        p.line(points([(0,-9),(3,-8),(6,-7),(9,-8)]),P[0])
        p.line(points([(-2,-5),(1,-6),(5,-6)]),P[1])
        p.line(points([(0,-4),(3,-3),(4,0)]),P[6])
        p.point(points([(0,-4)])[0],P[0])
    for i in range(w):
        for j in range(h):
            if abs(i-10)+abs(j-10)>6+t*4:
                p.point((i,j),(0,0,0,0))
    return im


def shard(t,w,h):
    im=Image.new("RGBA",(w,h))
    p=ImageDraw.Draw(im)
    for i in range(t,7-t):
        p.point((i,2),P[1+t])
        if i in (3,4) and t<2:
            p.point((i,1),P[0])
            p.point((i,3),P[2])
    return im


def path(a):
    return dict(x=f"-.48*Math.cos({a})-.66*Math.sin(2*{a})",
                z=f".87+((v.distance??3.64)-.87)*Math.sin({a})",
                y=f"1.18+.31*Math.sin(2*{a})+(.28+(v.dy??0))*Math.sin({a})")


cast=Cast("dusk_chakram",1.78,
          "v.u=Math.clamp((v.time-.1)/1.4,0,1);v.a=180*v.u;"
          "v.d=(v.time-.1-.047*(v.j+1))/1.4;v.b=180*v.d;")
cast.add(blade,.65625,gate(.1,1.53,.01,.01),angle=0,tilt=1.02,
         roll="v.time*695",anim="Math.min(v.u,1-v.u)*36",frames=4,**path("v.a"))
cast.add(shard,.21875,"v.d>.06&&v.d<.97?1:0",height=.15625,count=6,tilt=.5,
         roll="35*Math.cos(2*v.b)",anim="v.j*.6",frames=4,**path("v.b"))
texture=cast.texture
PARTICLE=cast.file()
