"""Generate the comic-history puppet pieces one at a time with local SD-Turbo.
SD-Turbo cannot lay out a whole separated part sheet, so each piece named in the
official tools/sheets.json prompts is generated on its own and composed later."""
import json, sys, torch
from pathlib import Path
from diffusers import AutoPipelineForText2Image
OUT=Path('/workspace/anim-kits/lemo-opuscar/styles/comic-history/demo/src/pieces'); OUT.mkdir(parents=True,exist_ok=True)
STY=("flat-coloured paper cut-out puppet piece with slightly rough hand-cut edges and subtle paper texture, "
     "children's book cartoon, simple shapes, one single isolated piece centered, nothing else, "
     "on a pure flat solid chroma green background, no text, no shadow")
FR="early-19th-century French general, our own original cartoon design"
PR="19th-century Prussian general, our own original cartoon design"
AL="young woman from Alsace in traditional 19th-century Alsatian costume, our own original cartoon design"
P={
 'fr_head_n':f"oversized round cartoon head of an {FR}, simple dot eyes, bold eyebrows, calm face, no hat, front view",
 'fr_head_angry':f"oversized round cartoon head of an {FR}, angry shouting open mouth, bold frowning eyebrows, no hat",
 'fr_head_smug':f"oversized round cartoon head of an {FR}, smug grin, raised eyebrow, no hat",
 'fr_head_wow':f"oversized round cartoon head of an {FR}, shocked face, round open mouth, raised eyebrows, no hat",
 'fr_hat':"big black Napoleonic bicorne hat with a red white blue cockade, side view",
 'fr_torso':f"tiny torso of an {FR}: navy blue coat with gold epaulettes and a red sash, white waistcoat, no head, no arms, no legs",
 'fr_uarm':"navy blue coat sleeve upper arm piece with a gold cuff edge, vertical, no hand",
 'fr_farm':"navy blue coat sleeve forearm with a white glove hand at the end, vertical",
 'fr_leg':"leg piece: white breeches and a tall black riding boot, vertical, foot at the bottom",
 'pr_head_n':f"oversized round cartoon head of a {PR}, big curled moustache, simple dot eyes, calm, no helmet",
 'pr_head_angry':f"oversized round cartoon head of a {PR}, big curled moustache, angry shouting mouth, frowning eyebrows, no helmet",
 'pr_head_smug':f"oversized round cartoon head of a {PR}, big curled moustache, smug grin, no helmet",
 'pr_head_wow':f"oversized round cartoon head of a {PR}, big curled moustache, shocked open mouth, no helmet",
 'pr_hat':"black Prussian pickelhaube spiked helmet with a gold eagle plate, side view",
 'pr_torso':f"tiny torso of a {PR}: dark blue-black military coat with gold buttons and gold epaulettes, no head, no arms, no legs",
 'pr_uarm':"dark blue-black military coat sleeve upper arm piece, vertical, no hand",
 'pr_farm':"dark blue-black military coat sleeve forearm with a white glove hand at the end, vertical",
 'pr_leg':"leg piece: dark trousers and a tall black boot, vertical, foot at the bottom",
 'pr_sabre':"a cavalry sabre with a brass hilt and curved steel blade, vertical, hilt at the top",
 'al_head_n':f"oversized round cartoon head of a {AL}, brown hair in a bun, rosy cheeks, simple dot eyes, calm",
 'al_head_worried':f"oversized round cartoon head of a {AL}, brown hair in a bun, worried face",
 'al_head_smile':f"oversized round cartoon head of a {AL}, brown hair in a bun, big smile, rosy cheeks",
 'al_head_old':"oversized round cartoon head of an old grandmother, grey hair in a bun, a few wrinkles, gentle smile, rosy cheeks",
 'al_head_oldwow':"oversized round cartoon head of an old grandmother, grey hair in a bun, surprised open mouth",
 'al_head_child':"small round cartoon head of a little girl, smiling, brown hair, rosy cheeks",
 'al_hat':"very large black ribbon bow headdress of traditional Alsatian costume, flat, front view",
 'al_torso':f"tiny torso of a {AL}: white puffed-sleeve blouse, black laced bodice, red skirt with a white apron, no head, no arms, no legs",
 'al_uarm':"white puffed blouse sleeve upper arm piece, vertical, no hand",
 'al_farm':"white blouse forearm with an open hand at the end, vertical",
 'al_leg':"leg piece: white stocking and a small black shoe, vertical, foot at the bottom",
}
only=set(sys.argv[1:])
sys.path.insert(0,'/workspace/anim-kits/tools-img'); import local_image_gen as LG
pipe=LG._pipe('txt2img'); pipe.set_progress_bar_config(disable=True)
rec={}
for k,v in P.items():
    if only and k not in only: continue
    out=OUT/f'{k}.png'
    if out.exists() and not only: continue
    W,H=(512,512) if ('head' in k or 'hat' in k or 'torso' in k) else (384,640)
    g=torch.Generator('cpu').manual_seed(11)
    img=pipe(f"{v}, {STY}",num_inference_steps=4,guidance_scale=0.0,width=W,height=H,generator=g).images[0]
    img.save(out); rec[k]={'prompt':f"{v}, {STY}",'seed':11,'steps':4,'size':[W,H]}; print(k,flush=True)
p=OUT/'pieces.json'; old=json.loads(p.read_text()) if p.exists() else {}; old.update(rec); p.write_text(json.dumps(old,indent=1))
print('PIECES_DONE')
