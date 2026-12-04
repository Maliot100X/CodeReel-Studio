"""Compose the three comic-history part sheets (src/sheet-{fr,pr,al}.png) from the
individually generated SD-Turbo pieces, placing every piece at the joint geometry
of the demo's RIG in index.html (so the pivots stay valid), on chroma green #00B140.
Pieces are cut out with the repo's BiRefNet-general ONNX matting model.
Writes layout.json: sheet -> piece name -> bbox, used to remap RIG part ids after extract.py."""
import json, math
import numpy as np, onnxruntime as ort
from PIL import Image
from pathlib import Path
D=Path('/workspace/anim-kits/lemo-opuscar/styles/comic-history/demo'); PC=D/'src/pieces'
MODEL='/workspace/anim-kits/lemo-opuscar/styles/briefing-board/demo/.models/birefnet-general.onnx'
so=ort.SessionOptions(); so.enable_cpu_mem_arena=False; so.enable_mem_pattern=False; so.intra_op_num_threads=4
sess=ort.InferenceSession(MODEL,so,providers=['CPUExecutionProvider'])
W,H=1672,941; GREEN=(0,177,64)
def cut(name):
    cache=PC/'cut'/f'{name}.png'
    if cache.exists(): return trim(name,Image.open(cache).convert('RGBA'))
    cache.parent.mkdir(exist_ok=True)
    im=Image.open(PC/f'{name}.png').convert('RGB')
    x=np.asarray(im.resize((1024,1024),Image.BICUBIC),np.float32)/255
    x=((x-[0.485,0.456,0.406])/[0.229,0.224,0.225]).transpose(2,0,1)[None].astype(np.float32)
    m=1/(1+np.exp(-sess.run(None,{sess.get_inputs()[0].name:x})[0][0,0]))
    m=np.asarray(Image.fromarray((m*255).astype(np.uint8)).resize(im.size,Image.BICUBIC),np.float32)/255
    m=np.where(m>0.5,1.0,0.0)
    # keep the largest component only
    from scipy import ndimage as ndi
    lab,n=ndi.label(m>0)
    if n>1:
        sizes=ndi.sum(m>0,lab,range(1,n+1)); m=(lab==(1+int(np.argmax(sizes)))).astype(float)
    m=ndi.binary_fill_holes(m>0).astype(float)
    rgba=np.dstack([np.asarray(im),(m*255).astype(np.uint8)])
    ys,xs=np.where(m>0); r=Image.fromarray(rgba.astype(np.uint8),'RGBA').crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
    r.save(cache); return trim(name,r)
def trim(name,r):
    # SD-Turbo draws the torso pieces as busts; cut them at the neck (narrowest mask row
    # between 15% and 65% height) so the separate head piece is the only head.
    if not name.endswith('_torso'): return r
    a=np.asarray(r)[...,3]>127; w=a.sum(1); h=len(w); lo,hi=int(.15*h),int(.65*h)
    neck=lo+int(np.argmin(w[lo:hi])); return r.crop((0,neck,r.width,h))
CUT={}
def piece(name, mirror=False):
    if name not in CUT: CUT[name]=cut(name)
    p=CUT[name]; return p.transpose(Image.FLIP_LEFT_RIGHT) if mirror else p
def fit(p, w, h):
    s=min(w/p.width,h/p.height); return p.resize((max(1,int(p.width*s)),max(1,int(p.height*s))),Image.LANCZOS)
def paste(cv,p,x,y,lay,key):
    x,y=int(round(x)),int(round(y)); cv.alpha_composite(p,(x,y)); lay[key]=[x,y,p.width,p.height]
def limb(cv,name,p0,p1,lay,key,mirror=False,wfrac=0.42,ext=14):
    L=math.dist(p0,p1)+2*ext; pc=piece(name,mirror)
    w=min(pc.width*L/pc.height, wfrac*L); pc=pc.resize((max(8,int(w)),int(L)),Image.LANCZOS)
    ang=math.degrees(math.atan2(p1[0]-p0[0],p1[1]-p0[1]))   # angle from vertical-down
    r=pc.rotate(ang,expand=True,resample=Image.BICUBIC)
    cx,cy=(p0[0]+p1[0])/2,(p0[1]+p1[1])/2
    paste(cv,r,cx-r.width/2,cy-r.height/2,lay,key)
def head(cv,name,hx,chin,top,lay,key,wmax):
    pc=fit(piece(name),wmax,chin-top+12); paste(cv,pc,hx-pc.width/2,chin+12-pc.height,lay,key)
def hat(cv,name,px,py,w,h,lay,key):
    pc=fit(piece(name),w,h); paste(cv,pc,px-pc.width/2,py-pc.height+10,lay,key)
def torso(cv,name,neck,shL,shR,hipL,hipR,lay,key,extra=0):
    x0=min(shL[0],hipL[0])-30; x1=max(shR[0],hipR[0])+30; y0=neck[1]-18; y1=max(hipL[1],hipR[1])+30+extra
    pc=piece(name).resize((int(x1-x0),int(y1-y0)),Image.LANCZOS); paste(cv,pc,x0,y0,lay,key)
layout={}
def sheet(k,build):
    cv=Image.new('RGBA',(W,H),GREEN+(255,)); lay={}; build(cv,lay); layout[k]=lay
    cv.convert('RGB').save(D/f'src/sheet-{k}.png'); print('sheet',k,len(lay))
def fr(cv,l):
    for nm,hx in [('n',163),('angry',453),('smug',739),('wow',1019)]: head(cv,f'fr_head_{nm}',hx,283,98,l,f'head_{nm}',240)
    hat(cv,'fr_hat',1405,272,300,170,l,'hat')
    torso(cv,'fr_torso',(657,332),(566,384),(751,384),(612,628),(700,628),l,'torso')
    limb(cv,'fr_uarm',(389,355),(268,475),l,'uarm_L'); limb(cv,'fr_uarm',(921,357),(1053,476),l,'uarm_R',True)
    limb(cv,'fr_farm',(241,527),(192,690),l,'farm_L'); limb(cv,'fr_farm',(1078,527),(1128,690),l,'farm_R',True)
    limb(cv,'fr_leg',(455,553),(360,860),l,'leg_L',wfrac=.36); limb(cv,'fr_leg',(869,548),(960,860),l,'leg_R',True,wfrac=.36)
def pr(cv,l):
    for nm,hx in [('n',185),('angry',502),('smug',820),('wow',1137)]: head(cv,f'pr_head_{nm}',hx,331,150,l,f'head_{nm}',250)
    hat(cv,'pr_hat',1472,300,230,190,l,'hat')
    torso(cv,'pr_torso',(690,362),(556,396),(820,394),(592,600),(795,600),l,'torso')
    limb(cv,'pr_uarm',(391,380),(203,459),l,'uarm_L'); limb(cv,'pr_uarm',(975,380),(1166,459),l,'uarm_R',True)
    limb(cv,'pr_farm',(369,527),(150,556),l,'farm_left'); limb(cv,'pr_farm',(1007,527),(1226,556),l,'farm_right',True)
    limb(cv,'pr_leg',(462,625),(330,890),l,'leg_L',wfrac=.33); limb(cv,'pr_leg',(911,625),(1040,890),l,'leg_R',True,wfrac=.33)
    limb(cv,'pr_sabre',(1430,405),(1430,860),l,'sabre',wfrac=.2,ext=4)
def al(cv,l):
    for nm,hx,hy in [('n',153,268),('worried',428,270),('smile',700,270),('old',968,276),('oldwow',1245,276),('child',1518,278)]:
        head(cv,f'al_head_{nm}',hx,hy,hy-200 if nm!='child' else hy-150,l,f'head_{nm}',230 if nm!='child' else 170)
    hat(cv,'al_hat',1370,437,330,120,l,'hat')
    torso(cv,'al_torso',(690,327),(583,345),(797,345),(560,690),(820,690),l,'torso',extra=-10)
    limb(cv,'al_uarm',(450,340),(380,442),l,'uarm_L',wfrac=.5); limb(cv,'al_uarm',(925,342),(995,442),l,'uarm_R',True,wfrac=.5)
    limb(cv,'al_farm',(343,485),(275,635),l,'farm_L'); limb(cv,'al_farm',(1032,485),(1105,635),l,'farm_R',True)
    limb(cv,'al_leg',(503,715),(440,875),l,'leg_L'); limb(cv,'al_leg',(868,715),(935,875),l,'leg_R',True)
sheet('fr',fr); sheet('pr',pr); sheet('al',al)
json.dump(layout,open('/workspace/anim-kits/lemo-comic-sheets/layout.json','w'),indent=1)
