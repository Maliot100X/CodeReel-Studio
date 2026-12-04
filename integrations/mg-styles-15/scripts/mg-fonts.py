import json,urllib.request,os,re,sys,urllib.parse
R=os.environ.get('MG_FONTS_DIR', '/workspace/anim-kits/mg-styles-15/assets/fonts')
def get(u): 
    req=urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}); return urllib.request.urlopen(req,timeout=120).read()
listing={}
def ls(fam):
    if fam not in listing:
        listing[fam]=[x['name'] for x in json.loads(get(f'https://api.github.com/repos/google/fonts/contents/ofl/{fam}'))]
    return listing[fam]
# (dest relative path, google family dir, candidate regex for source filename)
G=[('latin/anton/Anton-Regular.ttf','anton',r'^Anton-Regular\.ttf$'),
('latin/archivo/Archivo-Italic-VF.ttf','archivo',r'^Archivo-Italic\[.*\]\.ttf$'),
('latin/bebasneue/BebasNeue-Regular.ttf','bebasneue',r'^BebasNeue-Regular\.ttf$'),
('latin/caveat/Caveat-VF.ttf','caveat',r'^Caveat\[.*\]\.ttf$'),
('latin/chakrapetch/ChakraPetch-SemiBold.ttf','chakrapetch',r'^ChakraPetch-SemiBold\.ttf$'),
('latin/cormorantgaramond/CormorantGaramond-VF.ttf','cormorantgaramond',r'^CormorantGaramond\[.*\]\.ttf$'),
('latin/dmsans/DMSans-VF.ttf','dmsans',r'^DMSans\[.*\]\.ttf$'),
('latin/fredoka/Fredoka-VF.ttf','fredoka',r'^Fredoka\[.*\]\.ttf$'),
('latin/ibmplexmono/IBMPlexMono-Medium.ttf','ibmplexmono',r'^IBMPlexMono-Medium\.ttf$'),
('latin/ibmplexmono/IBMPlexMono-SemiBold.ttf','ibmplexmono',r'^IBMPlexMono-SemiBold\.ttf$'),
('latin/instrumentserif/InstrumentSerif-Italic.ttf','instrumentserif',r'^InstrumentSerif-Italic\.ttf$'),
('latin/instrumentserif/InstrumentSerif-Regular.ttf','instrumentserif',r'^InstrumentSerif-Regular\.ttf$'),
('latin/inter/Inter-VF.ttf','inter',r'^Inter\[.*\]\.ttf$'),
('latin/jetbrainsmono/JetBrainsMono-VF.ttf','jetbrainsmono',r'^JetBrainsMono\[.*\]\.ttf$'),
('latin/luckiestguy/LuckiestGuy-Regular.ttf','luckiestguy',r'^LuckiestGuy-Regular\.ttf$'),
('latin/michroma/Michroma-Regular.ttf','michroma',r'^Michroma-Regular\.ttf$'),
('latin/poppins/Poppins-Black.ttf','poppins',r'^Poppins-Black\.ttf$'),
('latin/poppins/Poppins-SemiBold.ttf','poppins',r'^Poppins-SemiBold\.ttf$'),
('latin/pressstart2p/PressStart2P-Regular.ttf','pressstart2p',r'^PressStart2P-Regular\.ttf$'),
('latin/rajdhani/Rajdhani-Bold.ttf','rajdhani',r'^Rajdhani-Bold\.ttf$'),
('latin/rajdhani/Rajdhani-SemiBold.ttf','rajdhani',r'^Rajdhani-SemiBold\.ttf$'),
('latin/sora/Sora-VF.ttf','sora',r'^Sora\[.*\]\.ttf$'),
('latin/unbounded/Unbounded-VF.ttf','unbounded',r'^Unbounded\[.*\]\.ttf$'),
('latin/vt323/VT323-Regular.ttf','vt323',r'^VT323-Regular\.ttf$'),
('cjk/notosanssc/NotoSansSC-VF.ttf','notosanssc',r'^NotoSansSC\[.*\]\.ttf$'),
('cjk/notoserifsc/NotoSerifSC-VF.ttf','notoserifsc',r'^NotoSerifSC\[.*\]\.ttf$'),
('cjk/longcang/LongCang-Regular.ttf','longcang',r'^LongCang-Regular\.ttf$'),
('cjk/zcoolkuaile/ZCOOLKuaiLe-Regular.ttf','zcoolkuaile',r'^ZCOOLKuaiLe-Regular\.ttf$'),
('../../demos/08-morph/assets/fonts/_Outfit-VF.ttf','outfit',r'^Outfit\[.*\]\.ttf$'),
('../../demos/10-synthwave/assets/fonts/MrDafoe-Regular.ttf','mrdafoe',r'^MrDafoe-Regular\.ttf$'),
('../../demos/03-isometric/assets/fonts/_Unbounded-VF.ttf','unbounded',r'^Unbounded\[.*\]\.ttf$'),
('../../demos/07-liquid/assets/_Fraunces-VF.ttf','fraunces',r'^Fraunces\[.*\]\.ttf$')]
for dest,fam,rx in G:
    p=os.path.join(R,dest)
    if os.path.exists(p) and os.path.getsize(p)>1000: print('have',dest); continue
    try:
        names=[n for n in ls(fam) if re.search(rx,n)]
        data=get('https://raw.githubusercontent.com/google/fonts/main/ofl/%s/%s'%(fam,urllib.parse.quote(names[0])))
        os.makedirs(os.path.dirname(p),exist_ok=True); open(p,'wb').write(data); print('ok',dest,len(data))
    except Exception as e: print('FAIL',dest,e)
