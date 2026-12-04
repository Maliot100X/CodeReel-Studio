import random, math
from PIL import Image, ImageDraw
S=3
def canvas(w,h,bg=(0,0,0,0)): return Image.new('RGBA',(w*S,h*S),bg)
def jl(d,pts,fill,width,j=1.2,seed=0,closed=False):
    r=random.Random(seed); P=[(x*S+r.uniform(-j,j)*S*.4,y*S+r.uniform(-j,j)*S*.4) for x,y in pts]
    if closed: P=P+[P[0]]
    d.line(P,fill=fill,width=int(width*S),joint='curve')
def circ(d,c,rad,fill=None,outline=None,width=3,seed=0):
    r=random.Random(seed); pts=[]
    for i in range(0,365,12):
        a=math.radians(i); rr=rad+r.uniform(-.8,.8)
        pts.append((c[0]+rr*math.cos(a),c[1]+rr*math.sin(a)))
    if fill: d.polygon([(x*S,y*S) for x,y in pts],fill=fill)
    if outline: jl(d,pts,outline,width,0.6,seed)
def fin(im): 
    w,h=im.size[0]//S,im.size[1]//S
    return im.resize((w,h),Image.LANCZOS)
def stick(d,x,y,scale=1.0,color=(30,30,40),body=None,arm='down',mouth='smile',seed=3,hat=None,limb_w=3.4):
    """simple jointed stick figure, x,y = hip."""
    s=scale; hx,hy=x,y-70*s; sh=(x,y-48*s)
    jl(d,[(x,y),sh],body or color,limb_w,seed=seed)
    jl(d,[(x,y),(x-14*s,y+34*s),(x-20*s,y+68*s)],color,limb_w,seed=seed+1)
    jl(d,[(x,y),(x+14*s,y+34*s),(x+22*s,y+68*s)],color,limb_w,seed=seed+2)
    arms={'down':[((x-14*s,y-18*s),(x-18*s,y-2*s)),((x+14*s,y-18*s),(x+18*s,y-2*s))],
          'up':[((x-22*s,y-30*s),(x-30*s,y-62*s)),((x+14*s,y-18*s),(x+18*s,y-2*s))],
          'hold':[((x+18*s,y-34*s),(x+36*s,y-36*s)),((x+16*s,y-28*s),(x+34*s,y-30*s))]}[arm]
    for (e,h) in arms: jl(d,[sh,e,h],color,limb_w,seed=seed+3)
    circ(d,(hx,hy),20*s,fill=(255,255,255,255),outline=color,width=limb_w,seed=seed)
    jl(d,[(hx-3*s,hy-20*s),(hx-8*s,hy-30*s)],color,2.6,seed=seed); jl(d,[(hx+2*s,hy-20*s),(hx+6*s,hy-31*s)],color,2.6,seed=seed+1)
    for ex in (-7,7): circ(d,(hx+ex*s,hy-3*s),1.8*s,fill=color,seed=seed)
    if mouth=='smile': jl(d,[(hx-7*s,hy+7*s),(hx,hy+11*s),(hx+7*s,hy+7*s)],color,2.4,seed=seed)
    elif mouth=='o': circ(d,(hx,hy+9*s),4*s,outline=color,width=2.4,seed=seed)
    else: jl(d,[(hx-6*s,hy+11*s),(hx,hy+8*s),(hx+6*s,hy+11*s)],color,2.4,seed=seed)
