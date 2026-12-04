"""Search Kokoro voice/speed settings so every newsreel announcer line passes
core/tts/asr_check.py exactly with the build's default model (base.en) AND small.
Only changes lines that fail. Writes results.json; does not touch voice/ unless --apply."""
import json, os, sys, itertools
import numpy as np, soundfile as sf, soxr
LIB='/workspace/anim-kits/lemo-opuscar'
sys.path.insert(0, LIB+'/core/tts')
import asr_check as A
from kokoro_onnx import Kokoro
HERE=LIB+'/styles/newsreel/demo'
k=Kokoro(LIB+'/core/tts/kokoro-v1.0.onnx', LIB+'/core/tts/voices-v1.0.bin')
def style(spec):
    if ':' not in spec and ',' not in spec: return spec
    acc=None
    for part in spec.split(','):
        n,w=(part.split(':')+['1'])[:2]; v=k.get_voice_style(n.strip())*float(w); acc=v if acc is None else acc+v
    return acc
def synth(text, voice, speed):
    a,sr=k.create(text, voice=style(voice), speed=speed, lang='en-us')
    nz=np.where(np.abs(a)>np.abs(a).max()*.02)[0]
    return a[max(0,nz[0]-int(.02*sr)):nz[-1]+int(.06*sr)], sr
models={m:A.load_model(m) for m in ('base.en','small')}
def hear(m,a,sr):
    y=soxr.resample(a.astype(np.float64),sr,16000,quality='HQ'); pad=np.zeros(int(.6*16000))
    segs,_=m.transcribe(np.concatenate([pad,y,pad]).astype(np.float32),beam_size=5,language='en',word_timestamps=True)
    tail=(len(y)+len(pad))/16000-.5
    segs=[s for s in segs if not (s.no_speech_prob>.5 and s.start>tail)]
    return ' '.join(s.text.strip() for s in segs)
lines=json.load(open(HERE+'/voice/lines.json'))
orig=json.load(open(HERE+'/voice/out/dur.json'))
target=sys.argv[1:] or [L['id'] for L in lines]
base_voice='am_liam:0.6,bm_george:0.4'
voices=[base_voice,'am_liam:0.7,bm_george:0.3','am_liam:0.5,bm_george:0.5','am_liam:0.8,bm_george:0.2','am_michael:0.6,bm_george:0.4','am_liam','am_michael:0.7,bm_george:0.3','am_adam:0.6,bm_george:0.4']
speeds=[1.18,1.15,1.12,1.1,1.2,1.22,1.08,1.05]
res={}
for L in lines:
    if L['id'] not in target: continue
    want=L.get('asr',L['text']); found=None; tries=[]
    sp0=L.get('speed',1.15)
    for v,s in itertools.product(voices,[sp0]+[x for x in speeds if x!=sp0]):
        a,sr=synth(L['text'],v,s); d=len(a)/sr
        if d>orig[L['id']]*1.08: continue   # must still fit the line's slot
        got={m:hear(mm,a,sr) for m,mm in models.items()}
        ok={m:A.compare(want,g,'en')[0] for m,g in got.items()}
        tries.append((v,s,round(d,3),got,ok))
        print(L['id'],v,s,round(d,3),ok,got['base.en'],flush=True)
        if all(ok.values()):
            found=dict(voice=v,speed=s,dur=round(d,3),heard=got); break
    res[L['id']]=found or {'FAILED':True,'tries':len(tries)}
json.dump(res,open('/workspace/anim-kits/lemo-newsreel-asr/results.json','w'),indent=1)
print('RESULT',json.dumps({k:(v.get('voice'),v.get('speed')) if 'voice' in v else 'FAILED' for k,v in res.items()}))
