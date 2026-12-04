import json
P='/workspace/anim-kits/stickman-styles-work/b3/proj/project.json'
p=json.load(open(P)); dur=2.5457
W='#f2f2f2'
def limb(id,x,y,L,keys,reason):
    return {"type":"group","id":id,"x":x,"y":y,"pivotX":0,"pivotY":0,"keys":keys,"motion":{"role":"actor","reason":reason},
      "children":[{"type":"path","commands":[["M",0,0],["L",0,L]],"stroke":W,"fill":"none","lineWidth":7}]}
def A(t,a): return {"t":t,"angle":a}
fig_x=380
hx=fig_x
layers=[
 {"type":"rect","x":760,"y":170,"w":340,"h":260,"radius":24,"fill":"#2a2a2e","stroke":W,"lineWidth":6},
 {"type":"rect","x":790,"y":200,"w":280,"h":200,"radius":12,"fill":"#555","stroke":"#bbb","lineWidth":3,"id":"screen","keys":[{"t":0,"alpha":0.4},{"t":1.0,"alpha":0.4},{"t":1.5,"alpha":1},{"t":2.54,"alpha":0.85}],"motion":{"role":"prop","reason":"The old TV flickers on when the character presses the knob"}},
 {"type":"path","commands":[["M",900,170],["L",850,110]],"stroke":W,"fill":"none","lineWidth":5},
 {"type":"path","commands":[["M",930,170],["L",980,105]],"stroke":W,"fill":"none","lineWidth":5},
 {"type":"ellipse","x":1042,"y":212,"w":22,"h":22,"fill":"#aaa","stroke":W,"lineWidth":3},
 {"type":"group","id":"actor","x":0,"y":0,"keys":[{"t":0,"x":0},{"t":1.2,"x":200},{"t":2.54,"x":205}],"motion":{"role":"actor","reason":"The figure walks to the TV"},"children":[
   limb("legL",fig_x,470,110,[A(0,0.4),A(0.3,-0.4),A(0.6,0.4),A(0.9,-0.4),A(1.2,0.3),A(2.54,0.05)],"legs swing as he walks"),
   limb("legR",fig_x,470,110,[A(0,-0.4),A(0.3,0.4),A(0.6,-0.4),A(0.9,0.4),A(1.2,-0.3),A(2.54,-0.05)],"legs swing as he walks"),
   {"type":"path","commands":[["M",fig_x,360],["L",fig_x,470]],"stroke":W,"fill":"none","lineWidth":7},
   {"type":"ellipse","x":fig_x-34,"y":290,"w":68,"h":68,"fill":"#111","stroke":W,"lineWidth":6},
   limb("armB",fig_x,385,85,[A(0,-0.5),A(0.3,0.5),A(0.6,-0.5),A(0.9,0.5),A(1.2,0.0),A(2.54,0.0)],"back arm swings"),
   limb("armF",fig_x,385,85,[A(0,0.5),A(0.3,-0.5),A(0.6,0.5),A(0.9,-0.5),A(1.2,-1.1),A(1.5,-1.55),A(1.7,-1.35),A(2.54,-1.55)],"front arm swings then reaches the knob"),
 ]}]
p['voice']={"path":"narration.wav","lead":0,"tail":0}
p['captions']=[{"start":0.05,"end":2.45,"text":"THE OLD TV FLICKERED ON."}]
p['shots']=[{"start":0,"end":dur,"layers":layers}]
p['sfx']=[{"time":1.45,"kind":"pop","gain":0.03}]
p['ambience']=[{"path":"ambience.wav","start":0,"end":dur,"gain":0.04}]
json.dump(p,open(P,'w'),indent=1)
