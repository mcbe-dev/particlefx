"""Vault sprites are rasterized on the block grid at their full deployed span."""
import math
from PIL import Image, ImageDraw

DENSITY = 16
PAD = 2
C = dict(b="#693c2c", c="#b17037", g="#e7a648", y="#ffda83", w="#fff1c2",
         n="#281c2c", s="#25435a", p="#d3b983", d="#132436", t="#006878", a="#0eb4ad", j="#5cead6", f="#d5fff1")


def pixels(half_extent):
    return max(1, math.floor(2 * half_extent * DENSITY + .5))


def draw(kind, frame, width, height):
    """Draw at native resolution. Coordinates below refer to individual texels."""
    im = Image.new("RGBA", (width, height))
    pen = ImageDraw.Draw(im)
    X, Y = width-1, height-1
    x, y = width//2, height//2

    def point(i, j, color):
        pen.point((i,j), C[color])

    def line(points, color, weight=1):
        pen.line(points, C[color], width=weight)

    def box(a, b, c, e, color):
        pen.rectangle((a,b,c,e), C[color])

    def poly(points, color):
        pen.polygon(points, C[color])

    def diamond(cx, cy, r, colors):
        for k, color in enumerate(colors):
            a = r-k
            if a >= 0:
                poly([(cx-a,cy),(cx,cy-a),(cx+a,cy),(cx,cy+a)],color)

    def polar(angle, r):
        a = math.radians(angle)
        return round(X/2+r*math.cos(a)), round(Y/2+r*math.sin(a))

    def ring(r, color, start=0, end=360, weight=1):
        line([polar(a,r) for a in range(start,end+1)],color,weight)

    def stamp(cx, cy, pattern):
        rows = pattern.strip().splitlines()
        left = cx - max(map(len, rows))//2
        for j,row in enumerate(rows):
            for i,k in enumerate(row):
                if k != ".":
                    point(left+i,cy+j-len(rows)//2,k)

    def jewel(cx,cy,r):
        # Facets meet off centre. A bronze seat casts a dark lower lip.
        if r < 3:
            diamond(cx,cy,r,"tjf")
            return
        diamond(cx,cy,r,"nbta")
        q=r-2
        for j in range(-q,q+1):
            for i in range(abs(j)-q,q-abs(j)+1):
                shade = ("j" if i<0 else "a") if j<=0 else ("a" if i<0 else "t")
                if i+j < -q*.53:
                    shade="f"
                elif abs(i)+abs(j)<q*.55:
                    shade="j"
                point(cx+i,cy+j,shade)
        point(cx-1,cy-1,"f")
        point(cx,cy-r+1,"y")

    if kind=="page":
        if width<10:
            stamp(x,y,"""
.yyyg.
.wyygc
.yccyg
.yyyyg
.wwyag
..ggc.
""")
        else:
            stamp(x,y,"""
..cgggggggggggggc....
.cywwwwwwwwwyyywgc...
.cwwppppppppppygwgc..
.gwpwwwwwwwwwyyggggc.
.gwwbbbwccwccwwppbbb.
.gwpbwbwwwwwwwwwwypb.
.gwpbbbwbbbbwbbwwypb.
.gwpwwwwwwwwwwwwwypb.
.cwpccbwwwccccwccypb.
..wpwwwwwwwwwwwwwypb.
.gwpbbbwbbwwbbbwwypb.
.gwpwwwwwwwwwwwwwypb.
.gwpcwwccccwwcwwgypb.
.gwpwwwwwwwwwwwgygbb.
.gwpccwccwwwycgdajgb.
.gwpwwwwwwwwygtjfjtb.
.gwyyyyyyypypcgtatgb.
.cggggggggggccbgcgb..
..bbbbbbbbbbbbc..c...
..............b..b...
""")
    elif kind in ("dial","seal","lens","rose"):
        r = (X-1)//2
        n = dict(dial=12,seal=8,lens=6,rose=8)[kind]
        for i in range(n):
            a = i*360//n
            gap = 6 if r<20 else 4
            ring(r-1,"y" if i%3==0 else "g",a+gap,a+360//n-gap)
            if r>=16:
                ring(r-3,"c",a+gap+2,a+360//n-gap-2)
                ring(r-5,"j",a+gap+4,a+gap+9)
            if r>=22:
                ring(r-2,"y",a+gap+2,a+360//n-gap-2)
            if kind=="dial":
                line([polar(a,r-7),polar(a,r)],"y",2)
                for delta in (10,20):
                    line([polar(a+delta,r-5),polar(a+delta,r-4)],"g")
                if i%3==0:
                    jewel(*polar(a,r-3),4)
            elif kind in ("rose","lens","seal"):
                radius = r*.25 if i%2==0 else r*.45
                pts = [polar(a,radius),polar(a-13,r*.54),polar(a,r*.85),polar(a+13,r*.54)]
                if r>10:
                    line(pts+[pts[0]],"a" if i%2 else "j",2 if r>27 else 1)
                    line([polar(a,r*.55),polar(a,r*.7)],"g",2)
                diamond(*polar(a,r-1),max(1,r//9),"gyj")
            else:
                line([polar(a,r-4),polar(a,r)],"j",2)
        if kind=="dial":
            ring(r-12,"t")
            for i in range(4):
                a=i*90
                poly([polar(a,r-10),polar(a-13,r-20),polar(a,r-17),polar(a+13,r-20)],"y")
            for angle,length in ((220,22),(335,30)):
                poly([polar(angle-90,3),polar(angle,length),polar(angle+90,3)],"a")
                line([(x,y),polar(angle,length)],"f",2)
            for a in range(45,360,90):
                jewel(*polar(a,29),3)
            jewel(x,y,6)
        else:
            jewel(x,y,max(1,r//5))
    elif kind=="rail":
        for side in (0,1):
            j = 1 if not side else Y-1
            sign = 1 if not side else -1
            for i in range(0,width,16):
                line([(i,j),(i+12,j)],"g")
                line([(i+6,j+sign),(i+12,j+sign)],"c")
                if i%32==0:
                    diamond(i+3,j+sign*2,2,"gyw")
                line([(i,j+sign),(i+5,j+sign)],"y")
                line([(i,j),(i,j+3*sign)],"g")
        for i in range(5,width-2,16):
            for k,c in [(0,"t"),(1,"a"),(2,"j")]:
                line([(i-4+k,y-4),(i+k,y),(i-4+k,y+4)],c)
            line([(i+3,y),(i+6,y)],"f")
    elif kind=="score":
        if height>20:
            for j in (-6,0,6):
                line([(0,y+j),(X,y+j)],"g" if j else "a")
        for i in range(6,width-4,16):
            j=y+int(math.sin(i*.18)*height*.17)
            line([(i+2,j),(i+2,j-6),(i+5,j-5)],"y",2)
            box(i-3,j-1,i+2,j+1,"t")
            box(i-2,j-2,i+1,j,"j")
            line([(i-2,j-1),(i,j-1)],"f")
    elif kind in ("bolt","fork"):
        # A continuous hot centre, broken streaks and pockets of open air.
        if height<=5:
            for i in range(width):
                point(i,y,"w")
                if i%12<8:
                    point(i,y-1,"g")
                if i%17<7:
                    point(i,y+1,"a")
        else:
            shades = "fjat" if kind=="bolt" else "wygc"
            for side in (-1,1):
                for i in range(width):
                    n = (i+frame*5+13*side)%41
                    r = int(height*(.10+.09*max(0,1-abs(n-15)/10)))
                    for j in range(r+1):
                        point(i,y+side*j,shades[min(3,j*4//(r+1))])
                for a,b,dy,drop in [(0,13,3,1),(19,25,6,-2),(34,60,4,-3),
                                    (44,49,9,1),(64,80,5,2),(86,96,8,-2),
                                    (103,128,4,2),(131,139,8,-3),(143,158,5,1)]:
                    offset=side*frame*3+(7 if side>0 else 0)
                    j=y+side*round((dy+3)*height/32)
                    for k in range(a,b):
                        t=(k-a)/(b-a)
                        q=j+side*round(t*drop)
                        point(k+offset,q,shades[1] if t<.58 else shades[2])
                        if .24<t<.65 and b-a>10:
                            point(k+offset,q+side,"g" if kind=="bolt" else "w")
            if height>=15:
                for i in range(9,width,37):
                    cy=y+(-1 if i%2 else 1)*(height//3)
                    diamond(i+frame*3,cy,2,"gyw")
    elif kind=="blast":
        # A flash breaks into overlapping, square-edged clouds and drifting flecks.
        # Each lobe has its own ignition, hot rim, hollow centre and burnout.
        for dx,dy,delay in ((0,0,0),(-5,2,1),(4,1,2),(2,-5,1),(-4,-3,0)):
            age=frame-delay
            if age<0 or age>=10:
                continue
            r=(1,2,4,4,4,4,4,3,3,2)[age]
            cx=x+round(dx*min(1,age/4))
            cy=y+round(dy*min(1,age/4))-max(0,age-5)//2
            for j in range(-r,r+1):
                for i in range(-r,r+1):
                    dist=max(abs(i),abs(j),round(.7*(abs(i)+abs(j))))
                    if dist>r or dist<age-2:
                        continue
                    if age>3 and (i//2*3+j//2*2+dx+age)%9<age-2:
                        continue
                    palette=("yww","ywf","wyf","ypw","gwy","ywp","pwy","ypp","ppp","ppp")[age]
                    shade=0 if dist==r else (1 if i+j>0 else 2)
                    point(cx+i,cy+j,palette[shade])
        if frame>1:
            for k in range(6):
                i,j=polar(60*k+21,frame+1)
                if frame+k%3<12:
                    point(i,j,"y" if k%2 else "j")
                    if frame<8:
                        line([(i,j),polar(60*k+21,frame+4)],"w",2)
    elif kind in ("flame","flare"):
        burnout = frame-3 if kind=="flame" else 0
        frame %= 4
        # Offset the tongues independently rather than stretching the whole flame.
        for a,w,h,lean in [(2,18,30,-8),(17,18,54,7),(27,23,42,-5),
                           (39,27,89,4),(57,15,59,10),(70,23,41,-6),(88,12,26,5)]:
            ht=round(h*height/100)
            start=a*width//100
            span=max(3,w*width//100)
            for j in range(ht):
                u=j/ht
                shift=round(lean*width/100*u+math.sin(7*u+frame*1.57+a)*u*width*.075)
                cx=start+span//2+shift
                r=round(span*.54*(1-u**1.48))
                for i in range(-r,r+1):
                    edge=(abs(i)/(r+1))*.47+u*.65
                    point(cx+i,Y-j,"fjat"[min(3,int(edge*4))])
            if a in (17,39,70):
                diamond(cx+1,Y-ht-3,1,"aj")
        for a,b in ((9,45),(35,70),(68,78),(85,58)):
            point(a*X//100,Y-(b*Y//100)-frame,"j")
        if burnout>0:
            # Break the trailing edge into little clumps as the heat rises.
            for i,j in list(ink_pixels(im)):
                edge=height*burnout/13 + 2*math.sin(i*.65) + (i*7%5)
                depth=Y-j-edge
                fleck=(i*13+j*7+i*j)%17
                if depth < -6 or (depth<2 and fleck<13):
                    im.putpixel((i,j),(0,0,0,0))
                elif depth<3:
                    point(i,j,"fj"[i%2])
    elif kind in ("star","seal_flash","spark"):
        if width<15:
            line([(0,y),(X,y)],"j")
            line([(x,0),(x,Y)],"j")
            diamond(x,y,width//4,"jf")
        else:
            # Four tapering steps, plus the corners of a broken gold setting.
            for sign in (-1,1):
                for i in range(x):
                    r=int(x*.42*(1-i/x)**3)
                    for j in range(-r,r+1):
                        shade="f" if abs(j)<max(1,r*.6) and i<x*.75 else ("j" if abs(j)<r else "a")
                        point(x+i*sign,y+j,shade)
                        point(x+j,y+i*sign,shade)
            for angle in range(45,360,90):
                ring(x*.58,"g",angle-14,angle+14)
                diamond(*polar(angle,x*.6),max(1,x//8),"gyw")
            diamond(x,y,max(1,x//6),"f")
    elif kind=="ember":
        stamp(x,y,("""
...a.
..aj.
a.ja.
ajfja
.jfj.
..j..
""","""
.a...
.ja..
.ja.a
ajfja
.jfj.
..a..
""","""
..a..
..j..
.aja.
.jfj.
..j..
.....
""","""
.....
..j..
..f..
.....
.....
.....
""","""
.....
..a..
.....
.....
.....
.....
""")[frame])
    elif kind in ("sabre","ink"):
        # As in gale_cut, the origin is the hand pivot, +texture Y is forward.
        head = min(84,-86+frame*24)
        tail = max(-86,-86+(frame-5)*20)
        colors = "ffjjat" if kind=="sabre" else "wyjtsdn"
        for j in range(height):
            for i in range(width):
                dx,dz=i-X/2,j-Y/2
                angle=math.degrees(math.atan2(dx,dz))
                if not tail<angle<head:
                    continue
                taper=min(1,(head-angle)/35,(angle-tail)/48)
                depth=width*.441-math.hypot(dx,dz)
                if 0<=depth<len(colors)*taper:
                    point(i,j,colors[int(depth)])
                elif 8<depth<8+2.4*taper and -68<angle<52:
                    point(i,j,"y" if kind=="sabre" else "a")
                elif -2.3<depth<-1 and int(angle+86)%37<20 and taper>.6:
                    point(i,j,"j" if kind=="sabre" else "g")
    else:
        raise ValueError(kind)
    return im



def ramp(start, length, t="v.time"):
    return f"Math.clamp(({t}-({start}))/({length}),0,1)"


def gate(start, end, rise=.12, fall=.2):
    return f"({ramp(start,rise)}*{ramp('v.time',fall,str(end))})"


def beat(at, duration=.46):
    return f"({gate(round(at-.055,3),round(at+duration,3),.055,round(duration*.65,3))})"


def transition(art, src, tick, radial=False):
    """Draw seven approach poses on the same grid as the intact eighth pose."""
    w,h=src.size
    cx,cy=(w-1)/2,(h-1)/2
    out=Image.new("RGBA",src.size)
    pen=ImageDraw.Draw(out)
    t=tick/8
    def glint(x,y,r):
        x,y=round(x),round(y)
        for k,c in enumerate("gyw"):
            a=r-k
            if a>=0:
                pen.polygon([(x-a,y),(x,y-a),(x+a,y),(x,y+a)],C[c])

    if art in ("dial","seal","lens","rose"):
        # Engrave the spokes outwards, then connect opposing arc segments.
        n={"dial":12,"seal":8,"lens":6,"rose":8}[art]
        radius=cx-1
        end=radius*min(1,tick/5)
        sweep=max(0,(tick-3)/5)
        for i,j in ink_pixels(src):
            x,y=i-cx,j-cy
            r=math.hypot(x,y)
            sector=(math.atan2(y,x)*n/math.tau+.5)%1-.5
            if (r<radius*.75 and r<=end) or (r>=radius*.75 and abs(sector)<sweep*.5):
                out.putpixel((i,j),src.getpixel((i,j)))
        for i in range(n):
            a=math.tau*i/n
            if tick<=4 and (i%2==0 or tick>2):
                glint(cx+end*math.cos(a),cy+end*math.sin(a),max(1,w//32))
            if tick>=5:
                for side in (-1,1):
                    p=a+side*sweep*math.pi/n
                    glint(cx+(radius-2)*math.cos(p),cy+(radius-2)*math.sin(p),1)
    elif art in ("rail","score"):
        # Whole sixteen-pixel chevrons land behind a pair of moving guide teeth.
        count=w//16
        for k in range(count):
            lag=k if art=="rail" else abs(k-count//2+.5)-.5
            stage=tick-lag*(7 if art=="rail" else 14)/count
            if stage<=0:
                continue
            left=k*16
            if stage>=1:
                out.paste(src.crop((left,0,left+16,h)),(left,0))
            else:
                sign=-1 if art=="score" and k<count/2 else 1
                for off,col in enumerate("tajfw"):
                    x=left+8+sign*(off-2)
                    pen.line([(x-sign*5,h//2-5),(x,h//2),(x-sign*5,h//2+5)],C[col])
                for j in (3,h-4):
                    glint(left+7,j,2)
    elif art in ("bolt","fork"):
        # The lance gains a spearhead. The cross lights from its intersection.
        twin=radial
        for i,j in ink_pixels(src):
            distance=abs(i-cx)*2 if twin else i
            if distance<w*t-abs(j-cy)*.7:
                out.putpixel((i,j),src.getpixel((i,j)))
        for sign in ((-1,1) if twin else (1,)):
            x=round(cx+sign*cx*t if twin else w*t)
            glint(x,h//2,min(5,h//3))
    elif art in ("flame","flare"):
        # Build each tongue or fracture separately, with a new cap on each pose.
        for k in range(7):
            l,r=round(w*k/7),round(w*(k+1)/7)
            strip=src.crop((l,0,r,h))
            bounds=strip.getbbox()
            if not bounds:
                continue
            lift=round((h-bounds[1])*(1-t)**(1.8 if k==3 else 1.1+(k%3)*.25))
            out.paste(strip,(l,lift))
            if tick>=3:
                glint((l+r)/2,max(1,bounds[1]+lift-3),1)
    elif art in ("page","seal_flash"):
        # Keep the approved paper animation and its torn diagonal.
        def order(p):
            i,j=p
            chip=((i//2*13+j//2*7+i*j)%11-5)*.022
            if art=="seal_flash":
                return max(abs((i+.5)/w-.5),abs((j+.5)/h-.5))*2+chip
            return .64*(1-(j+.5)/h)+.36*(i+.5)/w+chip
        points=sorted(ink_pixels(src),key=order)
        for p in points[:max(1,round(len(points)*t))]:
            out.putpixel(p,src.getpixel(p))
    else:
        # Light the core before the rays reach their deployed length.
        for i,j in ink_pixels(src):
            if abs(i-cx)+abs(j-cy)<=max(1,(cx+cy)*t*.8):
                out.putpixel((i,j),src.getpixel((i,j)))
        if w>=12 and tick<5:
            glint(cx,cy,min(3,tick))
    return out


def ink_pixels(src):
    return ((i,j) for j in range(src.height) for i in range(src.width) if src.getpixel((i,j))[3])


class Cast:
    """One emitter with indexed roles. Each upright face has a mirrored back."""
    def __init__(self, name, duration, setup="", slots_per_second=20):
        self.rate=slots_per_second
        self.name, self.duration, self.setup = name, duration, setup
        self.layers, self.frames, self.tiles = [], [], []

    def add(self, art, size, phase, *, x=0, y=.028, z=0, angle=0, roll=0,
            flat=False, count=1, anim=0, frames=1, tilt=0, height=None, release_at=None, radial=False):
        slot = sum(n for n,_ in self.layers)
        copies = 1 if flat else 2
        # Bedrock sizes are half-extents. Never resize a texel during a cast.
        height = size if height is None else height
        tw = pixels(size)
        th = pixels(height)
        tile = len(self.tiles)
        # Recipe-local flipbooks include their own entrance and release frames.
        steps = 0 if callable(art) or art in ("sabre","ink","ember","blast") else 7
        sprites = [art(i,tw,th) if callable(art) else draw(art,i,tw,th) for i in range(frames)]
        self.tiles.append(Image.new("RGBA",(tw,th)))
        self.tiles.extend(transition(art,sprites[0],tick,radial) for tick in range(1,steps+1))
        self.tiles.extend(sprites)
        if release_at is not None:
            # The back edge travels in the same direction as the leading edge.
            # Each phase bank shares the original full frame and blank tile.
            release=len(self.tiles)
            self.tiles.append(self.tiles[tile])
            for tick in range(1,steps+1):
                tail=sprites[tick%frames].copy()
                edge=round(tw*(1-tick/(steps+1)))
                for j in range(th):
                    cut=edge if art in ("rail","score") else edge+round(abs(j-th/2)*.65)
                    cut=min(tw,cut)
                    left=(tw-cut)//2 if radial else 0
                    tail.paste((0,0,0,0),(left,j,left+cut,j+1))
                self.tiles.append(tail)
            self.tiles.extend(sprites)
            tile=f"v.time>={release_at}?{release}:{tile}"
        self.frames.extend((art,i,tw,th) for i in range(frames))
        index = f"Math.floor((v.slot-{slot})/{copies})"
        normal = f"(v.heading+({angle}))"
        if flat:
            dx,dy,dz,rotation = 0,-1,0,f"({roll})-v.heading"
        else:
            dx,dy,dz = f"-v.sign*Math.sin({normal})",f"v.sign*({tilt})",f"v.sign*Math.cos({normal})"
            rotation = f"v.sign*({roll})"
        self.layers.append((count*copies,dict(
            j=index, px=x, py=y, pz=z, nx=dx, ny=dy, nz=dz, rot=rotation,
            phase=phase, base=tile, steps=steps, w=size, h=height,
            frame=f"Math.floor(Math.clamp({anim},0,{frames-1}))" if frames>1 else 0,
            tw=tw, th=th, flip=0 if flat else "v.sign<0")))

    @property
    def stride(self):
        return max(h for _,_,_,h in self.frames) + 2*PAD

    @property
    def column(self):
        return max(w for _,_,w,_ in self.frames) + 2*PAD

    def texture(self):
        im = Image.new("RGBA", (6*self.column,self.stride*((len(self.tiles)+2)//3)))
        for i,tile in enumerate(self.tiles):
            left = i%3*2*self.column
            top = i//3*self.stride+PAD
            im.paste(tile,(left+PAD,top))
            im.paste(tile.transpose(Image.Transpose.FLIP_LEFT_RIGHT),(left+self.column+PAD,top))
        return im

    def ranged_file(self, blocks, endpoints, centered=False):
        """Clip full-length artwork and reposition end details without scaling their pixels."""
        self.setup += f"v.reach=Math.clamp(v.distance??{blocks},0.01,{blocks});"
        width = pixels(blocks / 2)
        arts = (art for art, index, *_ in self.frames if index == 0)
        for art, (_, layer) in zip(arts, self.layers):
            if layer["tw"] == width:
                layer["w"] = "v.reach/2"
            if layer["tw"] == width or art in endpoints:
                for key in ("px", "pz"):
                    layer[key] = f"({layer[key]})*v.reach/{blocks}"
        result = self.file()
        uv = result["particle_effect"]["components"]["minecraft:particle_appearance_billboard"]["uv"]
        uv["uv_size"][0] = f"v.tw*(v.tw=={width}?v.reach/{blocks}:1)"
        origin = "0.5" if centered else "v.flip"
        uv["uv"][0] += f"+{origin}*(v.tw=={width}?{width}-16*v.reach:0)"
        return result

    def file(self):
        # Three samples per role. End the stream before the held pose.
        slots = sum(n for n,_ in self.layers)
        def choose(key):
            cursor, groups = 0, []
            for n,fields in self.layers:
                cursor += n
                value = str(fields[key])
                if groups and groups[-1][1] == value:
                    groups.pop()
                groups.append((cursor,value))
            return "".join(f"v.slot<{limit}?({value}):" for limit,value in groups[:-1])+f"({groups[-1][1]})"
        life=self.duration
        update = (f"v.birth={life}-v.particle_lifetime;v.time=v.birth+v.particle_age;"
                  f"v.slot=Math.clamp(Math.floor(v.birth*{self.rate}-0.001),0,{slots-1});"
                  "v.heading=v.yaw??0;v.sign=Math.mod(v.slot,2)==0?1:-1;")
        for key in self.layers[0][1]:
            update += f"v.{key}={choose(key)};"
            if key=="j":
                update += self.setup
        update += ("v.tile=v.base+(v.phase<=0.001?0:1+(v.phase<0.999&&v.steps>0?"
                   "Math.floor(v.phase*v.steps):v.steps+v.frame));")
        name=self.name
        return {"format_version":"1.10.0","particle_effect":{
            "description":{"identifier":"mcfx:"+name,"basic_render_parameters":{
                "material":"particles_alpha","texture":"textures/particle/mcfx/"+name}},
            "components":{
                "minecraft:emitter_lifetime_once":{"active_time":round(slots/self.rate+.005,3)},
                "minecraft:emitter_rate_steady":{"spawn_rate":self.rate*3,"max_particles":slots*3+1},
                "minecraft:emitter_shape_point":{},
                "minecraft:particle_lifetime_expression":{"max_lifetime":f"{life}-v.emitter_age"},
                "minecraft:particle_initialization":{"per_update_expression":update},
                "minecraft:particle_motion_parametric":{
                    "relative_position":["v.px*Math.cos(v.heading)-v.pz*Math.sin(v.heading)",
                                         "v.py","v.px*Math.sin(v.heading)+v.pz*Math.cos(v.heading)"],
                    "rotation":"v.rot"},
                "minecraft:particle_appearance_billboard":{
                    "size":["v.w","v.h"], "facing_camera_mode":"direction_z",
                    "direction":{"mode":"custom","custom_direction":["v.nx","v.ny","v.nz"]},
                    "uv":{"texture_width":6*self.column,"texture_height":self.stride*((len(self.tiles)+2)//3),
                          "uv":[f"{2*self.column}*Math.mod(v.tile,3)+{PAD}+v.flip*{self.column}",f"{self.stride}*Math.floor(v.tile/3)+{PAD}"],"uv_size":["v.tw","v.th"]}}
            }}}
