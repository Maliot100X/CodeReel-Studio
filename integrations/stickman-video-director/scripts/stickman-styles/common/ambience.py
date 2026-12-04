import numpy as np, soundfile as sf
sr=24000; n=sr*8; r=np.random.RandomState(7)
x=np.cumsum(r.randn(n)); x-=np.linspace(x[0],x[-1],n)
x=x/np.abs(x).max()*0.25
x+=0.05*np.sin(2*np.pi*60*np.arange(n)/sr)
f=int(sr*.5); x[:f]*=np.linspace(0,1,f); x[-f:]*=np.linspace(1,0,f)
sf.write('/workspace/anim-kits/stickman-styles-work/common/ambience.wav',x*0.5,sr)
