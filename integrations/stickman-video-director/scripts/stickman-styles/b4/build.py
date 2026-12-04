import json,math
D='/workspace/anim-kits/stickman-styles-work/b4/proj/'
p=json.load(open(D+'project.json')); h=json.load(open(D+'opening-layers.json')); fps=30
end=2.48; h['shot']['end']=end
change=1.0; rev=0.3
p['opening']=h['opening']; p['shots']=[h['shot']]
p['voice'].update({"path":"narration.wav","user_override":"Smoke proof uses a local Kokoro voice because the ElevenLabs Brian voice requires a paid key not installed here"})
p['captions']=[{"start":0.1,"end":2.4,"text":"Day three. The water is almost gone."}]
p['ambience']=[{"path":"ambience.wav","start":0,"end":end,"gain":0.04}]
p['picture_motion']={"author_id":"grok-bot","shots":[{"shot":0,"kind":"state_reveal","intent":"Jug level falls and survivor's expression turns to alarm","before":"Jug mostly full, calm face","after":"Jug nearly empty, alarmed face",
 "layer_ids":["hook-before","hook-after"],"region":h['opening']['picture']['region'],
 "times":{"before":math.floor((change-.1)*fps)/fps,"mid":round((change+rev/2)*fps)/fps,"after":math.ceil((change+rev+.05)*fps)/fps,"hold":math.floor(min(end-.08,change+rev+.4)*fps)/fps}}]}
json.dump(p,open(D+'project.json','w'),indent=1)
