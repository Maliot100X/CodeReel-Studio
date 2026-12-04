import numpy as np, soundfile as sf, sys, json
SR=24000
def sfx(kind,n=None):
    t=np.arange(int(SR*0.25))/SR
    if kind=='click': x=np.sin(2*np.pi*1800*t)*np.exp(-t*60)
    elif kind=='pop': x=np.sin(2*np.pi*(500+900*t*4)*t)*np.exp(-t*30)
    elif kind=='swish': x=np.random.RandomState(1).randn(len(t))*np.exp(-((t-.1)/.06)**2)*0.5
    elif kind=='chime': x=(np.sin(2*np.pi*880*t)+.5*np.sin(2*np.pi*1320*t))*np.exp(-t*12)*.6
    elif kind=='thud': x=np.sin(2*np.pi*90*t)*np.exp(-t*25)
    else: x=np.zeros_like(t)
    return x*0.5
def mix(voice,dur,events,out,vdelay=0.2,bed=0.012):
    n=int(SR*dur); y=np.zeros(n)
    if voice:
        v,sr=sf.read(voice); a=int(vdelay*SR); m=min(len(v),n-a); y[a:a+m]+=v[:m]*0.9
    for t,k in events:
        s=sfx(k); a=int(t*SR); m=min(len(s),n-a)
        if m>0: y[a:a+m]+=s[:m]*0.5
    tt=np.arange(n)/SR
    y+=bed*np.sin(2*np.pi*110*tt)*(0.5+0.5*np.sin(2*np.pi*.2*tt))  # subtle room-tone bed
    f=int(.15*SR); y[-f:]*=np.linspace(1,0,f)
    sf.write(out,np.clip(y,-1,1),SR)
if __name__=='__main__':
    c=json.loads(sys.argv[1]); mix(c.get('voice'),c['dur'],c.get('events',[]),c['out'],c.get('vdelay',.2))
