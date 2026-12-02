"""Render the original, text-free Night Flights screen prints. Requires Pillow and NumPy."""
from pathlib import Path
from math import cos, sin, pi, hypot
import hashlib

import numpy as np
from PIL import Image, ImageColor, ImageDraw

OUTPUT = Path(__file__).resolve().parents[1] / 'assets' / 'night-prints'
WIDTH, HEIGHT = 600, 400
SCALE = 1536 / WIDTH
INK = '#172343'
PAPER = '#e7e8dc'
MINT = '#a2e2c2'
LILAC = '#b7a4e0'
AMBER = '#efbb83'
TEAL = '#507f84'
PLUM = '#67557c'


def rgb(color):
    return np.array(ImageColor.getrgb(color))


def mix(a, b, amount):
    return tuple(np.rint(rgb(a) * (1 - amount) + rgb(b) * amount).astype(int))


def points(coords):
    return [(round(x * SCALE), round(y * SCALE)) for x, y in coords]


class Print:
    """Paths use a common print-space grid; render all details at full pixel size."""
    def __init__(self, background, glow, origin):
        self.background = background
        self.glow = glow
        self.origin = origin
        y, x = np.ogrid[:1024, :1536]
        distance = np.hypot((x / SCALE - origin[0]) / 530, (y / SCALE - origin[1]) / 400)
        field = np.maximum(0, 1 - distance) ** 1.5
        colors = rgb(background) + field[..., None] * (rgb(glow) - rgb(background))
        self.image = Image.fromarray(np.uint8(colors), 'RGB')
        self.draw = ImageDraw.Draw(self.image)

    def poly(self, vertices, color):
        self.draw.polygon(points(vertices), fill=color)

    def stroke(self, vertices, color, weight=1):
        self.draw.line(points(vertices), fill=color, width=max(1, round(SCALE * weight)), joint='curve')

    def oval(self, x, y, rx, ry, color):
        self.draw.ellipse(points([(x-rx,y-ry),(x+rx,y+ry)]), fill=color)

    def ring(self, x, y, rx, ry, color, weight=1, start=0, end=360, tilt=0):
        angle = np.linspace(start*pi/180, end*pi/180, max(30,int(abs(end-start)*.75)))
        rad = tilt*pi/180
        px, py = rx*np.cos(angle), ry*np.sin(angle)
        self.stroke(zip(x+px*cos(rad)-py*sin(rad), y+px*sin(rad)+py*cos(rad)),color,weight)

    def curve(self, controls, color, weight=1):
        a,b,c,d = np.array(controls)
        t = np.linspace(0,1,100)[:, None]
        self.stroke((1-t)**3*a + 3*(1-t)**2*t*b + 3*(1-t)*t**2*c + t**3*d, color, weight)

    def finish(self, slug):
        seed = int.from_bytes(hashlib.sha256(slug.encode()).digest()[:4], 'big')
        rng = np.random.default_rng(seed)
        value = np.array(self.image, dtype='int16')
        grain = rng.normal(0, 1.9, value.shape[:2]).astype('int16')
        value += grain[...,None]
        image = Image.fromarray(np.uint8(np.clip(value, 0, 255)), 'RGB')
        for width in [960,1536]:
            rendition = image if width==1536 else image.resize((width,640),Image.Resampling.LANCZOS)
            rendition.save(OUTPUT / f'{slug}-{width}.webp',quality=87,method=5)


def plate(art, x, y, width, depth, height, top, left, right):
    """Three faces of an axonometric slab or box."""
    a,b,c,d = [(x,y), (x+width,y-width*.4), (x+width+depth,y-width*.4+depth*.54), (x+depth,y+depth*.54)]
    def down(p):
        return p[0],p[1]+height
    art.poly([a,d,down(d),down(a)],left)
    art.poly([d,c,down(c),down(d)],right)
    art.poly([a,b,c,d],top)
    return a,b,c,d


def disk_lines(a,x,y,r,color,step=4):
    for dy in np.arange(-r+1,r,step):
        span=(r*r-dy*dy)**.5
        a.stroke([(x-span,y+dy),(x+span,y+dy)],color,.62)


def quantitative(a):
    # A family of simulated paths against a single lit reference trajectory.
    for y in range(75,326,42):
        a.stroke([(52,y),(548,y)],'#425369',.6)
    for x in range(60,555,41):
        a.stroke([(x,72),(x,326)],'#425369',.6)
    x=np.linspace(62,540,280)
    u=(x-62)/478
    for k in range(51):
        offset=(k-25)/25
        y=278-165*u+19*np.sin(u*19)+13*np.sin(u*9+.3)+offset*(9+48*np.sin(pi*u*.9)**2+17*u)
        a.stroke(zip(x,y),mix(TEAL,LILAC,k/51),1)
    y=277-165*u+19*np.sin(u*19)+13*np.sin(u*9+.3)
    a.stroke(zip(x,y),PAPER,3.0)
    for idx in [0,81,166,279]:
        a.oval(x[idx],y[idx],5,5,AMBER)


def garden(a):
    # Small book, strongly folded spine, organic graphite veins in each leaf.
    a.oval(326,332,155,11,'#192f43')
    a.poly([(102,262),(261,245),(327,282),(479,230),(478,270),(326,325),(262,291),(103,302)],INK)
    a.poly([(105,253),(258,232),(320,269),(320,311),(261,280),(104,291)],PAPER)
    a.poly([(320,269),(476,219),(476,254),(320,311)],LILAC)
    for k in range(5):
        a.stroke([(107,271+4*k),(259,252+5*k),(319,285+5*k)],TEAL,.7)
        a.stroke([(322,284+5*k),(475,233+4*k)],PLUM,.7)
    a.curve([(320,271),(303,218),(346,160),(328,83)],MINT,3)
    for x,y,dx,dy,col in [(318,221,-96,-42,MINT),(321,196,100,-65,'#92bd97'),(331,156,-74,-55,LILAC),(329,114,50,-48,AMBER)]:
        t=np.linspace(0,1,100)
        norm=hypot(dx,dy)
        bulge=np.sin(pi*t)**.80*norm*.21
        center=np.column_stack((x+dx*t,y+dy*t))
        normvec=np.array([-dy/norm,dx/norm])
        left=center+bulge[:,None]*normvec
        right=center-bulge[:,None]*normvec*.55
        a.poly([*left,*right[::-1]],col)
        a.stroke(center,TEAL,1)
        for j in range(8,86,9):
            a.stroke([center[j],left[min(98,j+12)]],TEAL,.6)


def old_posts(a):
    # Loose instant prints, each with a small pictorial memory.
    for x,y,angle,color in [(97,109,-15,'#739996'),(236,84,6,LILAC),(277,155,-9,PAPER)]:
        c,s=cos(angle*pi/180),sin(angle*pi/180)
        def p(u,v):return (x+u*c-v*s,y+u*s+v*c)
        def box(u,v,w,h,col):a.poly([p(u,v),p(u+w,v),p(u+w,v+h),p(u,v+h)],col)
        box(3,6,186,130,'#17243a')
        box(0,0,186,130,color)
        box(7,7,172,98,INK)
        for k in range(8):
            path=[p(t,64+7*sin(t/23+k*.21)+k*4) for t in range(8,179,3)]
            a.stroke(path,mix('#415578','#8ea99d',k/8),1.6)
        px,py=p(128,36)
        a.oval(px,py,14,14,AMBER)
        for j in [14,28,42]:
            a.stroke([p(j,115),p(j+6,115)],PLUM,1.2)


def map_path(a):
    folds=[[(65,166),(191,102),(191,288),(65,337)],[(191,102),(312,161),(312,335),(191,288)],[(312,161),(443,95),(443,268),(312,335)],[(443,95),(536,132),(536,303),(443,268)]]
    for shape,col in zip(folds,[MINT,'#75a79b',PAPER,'#9babb1']):a.poly(shape,col)
    route=[(87,278),(140,256),(162,210),(198,198),(229,232),(268,236),(310,263),(345,239),(370,190),(405,174),(454,195),(490,171)]
    a.stroke(route,INK,4)
    for x,y in [route[0],route[4],route[8],route[-1]]:
        a.oval(x,y,6,6,INK);a.oval(x,y,2.8,2.8,AMBER)
    for r in [41,45,49]:a.ring(456,102,r,r,INK,1)
    a.oval(456,102,37,37,INK)
    a.poly([(472,78),(459,108),(442,125),(450,97)],PAPER)
    a.poly([(472,78),(456,103),(450,97)],LILAC)


def night_talk(a):
    a.oval(305,169,108,108,'#bda7dc')
    disk_lines(a,305,169,104,PLUM,4.5)
    a.poly([(112,231),(254,188),(390,227),(264,281)],'#cdbbca')
    a.poly([(112,231),(264,281),(264,290),(112,239)],TEAL)
    a.poly([(264,281),(390,227),(390,236),(264,290)],'#788aa1')
    for x,y in [(133,244),(257,286),(371,245)]:a.stroke([(x,y),(x,y+46)],INK,5)
    for x,y,m in [(146,192,1),(444,169,-1)]:
        a.poly([(x,y),(x+8*m,y+34),(x+47*m,y+48),(x+42*m,y+19)],MINT)
        a.poly([(x+8*m,y+34),(x+47*m,y+48),(x+67*m,y+36),(x+29*m,y+25)],'#739690')
        for dx,dy in [(8,34),(47,48),(67,36)]:a.stroke([(x+dx*m,y+dy),(x+(dx-3)*m,y+dy+51)],MINT,3)
    a.oval(261,225,13,5,INK);a.oval(261,219,10,4,PAPER)
    a.oval(287,217,9,4,INK)


def mathematics(a):
    # Project a half-twisted ribbon and paint its cross-sections back to front.
    def project(t,v):
        radius=124+v*cos(t/2)
        x=radius*cos(t);y=radius*sin(t)
        return 302+x+.26*y,198+.52*y-v*sin(t/2)
    samples=np.linspace(0,2*pi,330)
    for i in sorted(range(len(samples)-1),key=lambda i:sin(samples[i])):
        t,s=samples[i:i+2]
        a.poly([project(t,-39),project(s,-39),project(s,39),project(t,39)],mix(MINT,LILAC,(cos(t)+1)/2))
        if i%3==0:a.stroke([project(t,-39),project(t,39)],PLUM,.65)
    for r in [155,160]:
        a.ring(302,206,r,75,'#46546b',.7,10,155,-13)
    a.oval(440,97,6,6,AMBER)


def track(a):
    # Section of a tartan running track photographed from directly above.
    for i in range(11):
        r=72+i*7.1
        path=[(30,90+r),(313,90+r)]
        path += [(313+r*cos(t),90+r*sin(t)) for t in np.linspace(pi/2,-pi/2,150)]
        path += [(165,90-r)]
        a.stroke(path,mix('#a58bb6',PAPER,i/11),1.35)
    for r in [155,163,171]:
        path=[(-8,90+r),(313,90+r)]
        path += [(313+r*cos(t),90+r*sin(t)) for t in np.linspace(pi/2,-pi/2,160)]
        a.stroke(path,'#cebdc8',1)
    for i in range(12):
        x=58+26*i
        a.stroke([(x,289),(x+18,289)],'#9282a0',1)
    for x,y,col in [(220,198,AMBER),(286,184,MINT),(351,197,PAPER)]:
        a.stroke([(x-28,y),(x-3,y)],col,2)
        a.oval(x,y,4.5,3.3,col)


def server(a):
    a.ring(300,245,220,73,'#77828b',.8,15,319,-10)
    a.stroke([(165,254),(246,300),(354,256),(401,282),(503,244)],MINT,2)
    for x,y in [(136,171),(303,136)]:
        plate(a,x-12,y+78,86,73,9,'#718d8e',TEAL,INK)
        for j in range(4):
            a1,b,c,d=plate(a,x,y+59-j*20,73,60,17,'#bac3bf' if j==3 else TEAL,'#5a727f','#263851')
            a.stroke([(d[0]+6,d[1]+6),(c[0]-6,c[1]+6)],'#657b87',1)
            a.oval(d[0]+10,d[1]+9,1.6,1.6,AMBER)
        for j in range(8):
            a.stroke([(x+20+j*5,y+1-j*2),(x+52+j*5,y+19-j*2)],TEAL,1)
    a.oval(504,244,6,4,AMBER)


def touchpad(a):
    for y,col in [(242,TEAL),(207,'#80989e'),(150,LILAC)]:
        a1,b,c,d=plate(a,109,y,228,119,6,col,'#8da6a6',INK)
        if y==150:
            a.stroke([a1,b,c,d,a1],PAPER,1.3)
        if y==242:
            a.poly([(265,299),(298,317),(337,301),(374,322),(400,311),(407,318),(375,331),(336,310),(296,326),(257,304)],AMBER)
    for x,y in [(114,167),(330,79),(453,157)]:
        for dy in range(0,70,9):a.stroke([(x,y+dy),(x,y+dy+3)],'#9ab0b5',.8)


def maintenance(a):
    for y in [138,180,222,264]:
        for x in [138,242,346]:
            if x==242 and y==180:continue
            plate(a,x,y,76,36,28,'#9ba6ab','#668181','#3f5268')
            a.stroke([(x+49,y+19),(x+71,y+10)],PAPER,2.7)
    x,y=261,200
    plate(a,x,y,76,54,25,MINT,TEAL,'#a292bd')
    for off in [0,8,16]:
        a.poly([(x+12+off,y-3+off*.45),(x+69+off,y-25+off*.45),(x+69+off,y-44+off*.45),(x+12+off,y-22+off*.45)],mix(AMBER,PAPER,off/20))
    a.stroke([(x+66,y+26),(x+84,y+18)],PAPER,2.7)


def ai_flow(a):
    # Die-cut stencil: one form changes from points to wire to a solid object.
    for k,(x,y) in enumerate([(91,197),(247,187),(392,175)]):
        w,d=63,47
        a1,b,c,p=[(x,y),(x+w,y-28),(x+w+d,y-2),(x+d,y+26)]
        faces=[[a1,b,c,p],[a1,p,(p[0],p[1]+60),(x,y+60)],[p,c,(c[0],c[1]+60),(p[0],p[1]+60)]]
        for face,col in zip(faces,[LILAC,MINT,'#70999f']):
            v=np.array(face,dtype=float)
            if k==2:
                a.poly(face,col)
            for j in range(11):
                l=v[0]*(1-j/10)+v[3]*j/10
                r=v[1]*(1-j/10)+v[2]*j/10
                if k==0:
                    for t in np.linspace(0,1,12):
                        q=l*(1-t)+r*t;a.oval(*q,1,1,col)
                elif k==1:
                    a.stroke([l,r],col,.85)
            if k==1:a.stroke([*face,face[0]],PAPER,1.1)
    a.curve([(88,279),(177,334),(388,334),(494,263)],'#879ba8',.9)
    a.oval(303,310,4,4,AMBER)


def website(a):
    x=110
    for y,col in [(254,TEAL),(221,'#9695b7'),(184,PAPER)]:
        plate(a,x,y,259,114,5,col,'#83a399',PLUM)
    def uv(u,v):return (x+u+v,184-u*.4+v*.54)
    def tile(u,v,w,h,col):a.poly([uv(u,v),uv(u+w,v),uv(u+w,v+h),uv(u,v+h)],col)
    tile(10,9,239,10,INK)
    tile(10,25,105,71,'#778598')
    tile(123,25,125,25,LILAC)
    for i in range(4):tile(123,57+i*9,117-(i%3)*17,2.5,TEAL)
    for k in range(5):a.stroke([uv(19,77+k*3),uv(51,48+k*3),uv(72,66+k*3),uv(96,42+k*3)],PAPER,.95)


def briefing(a):
    # Three envelopes, a low sun, and the long shadows of a morning post.
    a.oval(388,139,69,69,AMBER);disk_lines(a,388,139,68,'#b88186',5)
    for x,y,w,h,col in [(98,179,174,97,TEAL),(186,154,179,98,LILAC),(249,206,183,100,PAPER)]:
        shape=[(x,y),(x+w,y-18),(x+w+9,y+h-18),(x+9,y+h)]
        a.poly([(u+5,v+9) for u,v in shape],INK);a.poly(shape,col)
        a.stroke([(x,y),(x+w*.5,y+h*.52),(x+w,y-18)],INK,2)
        a.stroke([(x+9,y+h),(x+w*.35,y+h*.39)],INK,1)
        a.stroke([(x+w+9,y+h-18),(x+w*.66,y+h*.33)],INK,1)
    a.oval(350,248,12,12,'#b89bc3');a.ring(350,248,8,8,INK,.7)


def newspaper(a):
    shape=[(105,114),(274,124),(405,88),(466,288),(315,332),(145,309)]
    a.poly([(x+8,y+10) for x,y in shape],INK)
    a.poly([shape[i] for i in [0,1,4,5]],PAPER)
    a.poly([shape[i] for i in [1,2,3,4]],'#a8b1b9')
    for u in np.linspace(0,1,23):
        x=126+134*u
        a.stroke([(x,136+u*7),(x+3,151+u*7)],INK,2.4)
    a.poly([(130,163),(258,169),(270,234),(143,226)],INK)
    a.oval(201,200,20,20,AMBER);a.ring(201,200,34,7,LILAC,2,0,360,-22)
    for k in range(8):
        a.stroke([(149+k*1.5,244+6*k),(266+k*1.5,249+6*k)],TEAL,1.3)
    for k in range(22):
        a.stroke([(290+k*1.7,136+7.5*k),(391+k*1.7-(k%4)*5,109+7.5*k)],INK,1.4)
    a.oval(451,85,28,28,MINT)
    a.ring(451,85,51,9,PAPER,2,0,360,-16)


def film(a):
    # Perspective film travels through five miniature skylines.
    for frame in range(5):
        x=22+frame*106;y=133+19*sin(frame*1.2);w,h=117,116
        slope=-.27
        def pos(u,v):return x+u,y+u*slope+v
        a.poly([pos(0,0),pos(w,0),pos(w,h),pos(0,h)],INK)
        for k in range(8):
            for v in (5,h-11):
                a.poly([pos(k*14+3,v),pos(k*14+10,v),pos(k*14+10,v+5),pos(k*14+3,v+5)],PAPER)
        a.poly([pos(5,15),pos(w-5,15),pos(w-5,h-16),pos(5,h-16)],mix(PLUM,TEAL,frame/4))
        cx,cy=pos(32+frame*4,39);a.oval(cx,cy,8,8,AMBER)
        for j in range(10):
            u=6+j*10; bh=14+29*(sin(j*3.4+frame*1.2)*.5+.5)
            a.poly([pos(u,h-16),pos(u,h-16-bh),pos(u+9,h-16-bh),pos(u+9,h-16)],INK)
            for dy in np.arange(4,bh-2,6):a.stroke([pos(u+2,h-16-dy),pos(u+5,h-16-dy)],AMBER,.75)
    for j in range(3):a.curve([(-10,274+j*6),(141,375+j*6),(394,148+j*6),(625,290+j*6)],TEAL,1)


def vinyl(a):
    a.poly([(133,92),(351,118),(323,323),(103,295)],'#b495bc')
    for k in range(34):
        y=117+k*4.7
        a.stroke([(148-k*.48,y),(300-k*.48,y+18)],mix(PLUM,LILAC,k/34),1)
    a.oval(336,204,111,111,INK)
    for k in np.arange(39,109,2.7):a.ring(336,204,k,k,mix('#28344e','#747e92',(sin(k*2.3)+1)*.45),.8)
    a.oval(336,204,36,36,MINT);a.oval(336,204,5,5,INK)
    a.poly([(111,253),(238,272),(231,315),(104,296)],AMBER)
    for j in range(17):a.stroke([(139+j*4.4,261+j*.7),(136+j*4.4,277+j*.7)],INK,1 if j%3 else 2)


def neighborhood(a):
    # Intersections and jogging route are illustrative, with no real coordinates.
    def p(u,v):return 301+u*1.07+v*.61,193-u*.3+v*.82
    for i in range(-5,5):
        for j in range(-3,3):
            u,v=i*40,j*41
            if (i+j)%6==0:
                color='#76978b'
            else:color=mix('#526780','#768995',((i*7+j*5)%9)/8)
            a.poly([p(u+3,v+4),p(u+35,v+4),p(u+35,v+37),p(u+3,v+37)],color)
    pts=[p(u*40,v*41) for u,v in [(-3,1),(-3,0),(-2,0),(-2,-2),(0,-2),(0,-1),(2,-1),(2,1),(1,1),(1,2),(-1,2),(-1,1),(-3,1)]]
    a.stroke(pts,INK,8);a.stroke(pts,MINT,3)
    x,y=pts[0];a.oval(x,y,8,8,AMBER);a.oval(x,y,3,3,INK)
    for idx in [3,7,9]:
        x,y=pts[idx];a.oval(x,y,3,3,PAPER)


def motorsport(a):
    ts=np.linspace(0,1,330)[:,None]
    a1,b,c,d=np.array([(-22,308),(238,277),(501,-59),(484,145)])
    path=(1-ts)**3*a1+3*(1-ts)**2*ts*b+3*(1-ts)*ts**2*c+ts**3*d
    a1,b,c,d=np.array([(484,145),(477,244),(291,239),(628,310)])
    path=np.vstack((path,((1-ts)**3*a1+3*(1-ts)**2*ts*b+3*(1-ts)*ts**2*c+ts**3*d)[1:]))
    a.stroke(path,PAPER,66);a.stroke(path,INK,61)
    delta=np.gradient(path,axis=0);tangent=delta/np.linalg.norm(delta,axis=1)[:,None]
    norm=np.column_stack((-tangent[:,1],tangent[:,0]))
    for k in range(0,len(path)-8,14):
        a.stroke((path+norm*29)[k:k+8],AMBER,4)
    for i,(k,col) in enumerate([(193,MINT),(314,LILAC),(518,AMBER)]):
        pt=path[k]+norm[k]*((i-1)*10)
        t,n=tangent[k],norm[k]
        def corner(x,y):return pt+t*x+n*y
        a.poly([corner(-11,-4),corner(2,-3),corner(11,-1),corner(11,1),corner(2,3),corner(-11,4)],col)
        for x,y in [(-7,-4),(-7,4),(6,-3),(6,3)]:a.stroke([corner(x-2,y),corner(x+2,y)],PAPER,2)
        for dy in [-2,2]:a.stroke([corner(-34,dy),corner(-15,dy)],col,.85)


def mail(a):
    for j in range(5):
        a.curve([(49,295+j*4),(31,156+j*5),(219,323+j*4),(268,205+j*3)],mix(TEAL,LILAC,j/5),1.1)
    a.poly([(133,169),(469,85),(317,302),(267,221)],'#c5ced0')
    a.poly([(133,169),(469,85),(267,221)],PAPER)
    a.poly([(267,221),(469,85),(285,234),(280,270)],PLUM)
    a.poly([(285,234),(469,85),(317,302)],MINT)
    a.stroke([(172,170),(400,112)],'#96b2ac',.8)
    a.oval(111,269,3.7,3.7,AMBER)


# Ground, light source, focal origin and bespoke illustration for each written topic.
DESIGNS = {
    'a-share-quant-research':('#15243b','#42465e',(424,164),quantitative),
    'garden-origin':('#193146','#425568',(273,169),garden),
    'x-notes':('#27334e','#705f76',(217,133),old_posts),
    'my-path':('#22374c','#627d79',(394,188),map_path),
    'night-talk':('#19233d','#5f516e',(289,154),night_talk),
    'engineering-study':('#142b42','#414f67',(306,199),mathematics),
    'study-rhythm':('#503957','#a18ba3',(445,74),track),
    'vps-review':('#1e2e49','#556877',(366,160),server),
    'touchpad-review':('#282e4b','#68607b',(370,137),touchpad),
    'system-maintenance':('#263851','#617a79',(265,219),maintenance),
    'ai-workflow':('#19253d','#3f526b',(275,220),ai_flow),
    'website-build':('#34364f','#7e7a87',(392,129),website),
    'briefing-process':('#303950','#836d83',(404,138),briefing),
    'parallel-universe':('#292f50','#716282',(394,102),newspaper),
    'night-video':('#2b3e56','#82738c',(356,173),film),
    'creative-reading':('#314357','#708780',(338,220),vinyl),
    'network-life':('#1d3041','#51696d',(290,195),neighborhood),
    'f1-business':('#32374c','#72687e',(456,124),motorsport),
    'contact-me':('#21334b','#606a87',(396,124),mail),
}


def main():
    OUTPUT.mkdir(parents=True,exist_ok=True)
    for slug,(ground,light,origin,draw) in DESIGNS.items():
        art=Print(ground,light,origin)
        draw(art)
        art.finish(slug)


if __name__=='__main__':
    main()
