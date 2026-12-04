import json
P='/workspace/anim-kits/stickman-styles-work/b2/proj/project.json'
p=json.load(open(P)); dur=3.2289
def img(id,path,x,y,w,keys,reason,role='actor',**kw):
    l={"type":"image","id":id,"path":path,"x":x,"y":y,"w":w,"keys":keys,"motion":{"role":role,"reason":reason}};l.update(kw);return l
p['voice']={"path":"narration.wav","lead":0,"tail":0}
p['captions']=[{"start":0.05,"end":3.1,"text":"Last night I could not sleep, so I made a warm cup of tea."}]
p['shots']=[{"start":0,"end":dur,"layers":[
 {"type":"image","path":"art/bg.png","x":0,"y":0,"w":1280},
 img("moon","art/moon.png",235,115,110,[{"t":0,"alpha":0.4},{"t":1.5,"alpha":1},{"t":3.2,"alpha":0.6}],"The moon brightens in the window as the night is described",role='prop'),
 img("fig","art/fig.png",560,200,430,[{"t":0,"y":210,"angle":-0.02},{"t":1.2,"y":196,"angle":0.02},{"t":2.4,"y":206,"angle":-0.015},{"t":3.2,"y":198,"angle":0.01}],"The sleepless character sways and lifts the cup"),
 img("steam","art/cup.png",840,330,120,[{"t":0,"y":340,"alpha":0.4},{"t":1.5,"y":324,"alpha":1},{"t":3.2,"y":336,"alpha":0.6}],"Steam curls off the warm cup",role='prop')]}]
p['sfx']=[{"time":0.2,"kind":"pop","gain":0.03},{"time":2.4,"kind":"chime","gain":0.03}]
p['ambience']=[{"path":"ambience.wav","start":0,"end":3.2289,"gain":0.04}]
json.dump(p,open(P,'w'),indent=1)
