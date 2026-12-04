import re,glob,os,collections,json
miss=collections.OrderedDict(); ok=0
for d in sorted(glob.glob('styles/*/demo')):
    s=d.split('/')[1]; css=''
    for f in glob.glob(d+'/**/*.html',recursive=True)+glob.glob(d+'/**/*.css',recursive=True)+glob.glob(d+'/**/*.js',recursive=True):
        if 'node_modules' in f or '/vendor/' in f: continue
        css+=open(f,encoding='utf8',errors='ignore').read()
    m=[]; names={n for _,_,fs in os.walk(d) for n in fs}
    for b in re.findall(r"@font-face\s*\{[^}]*\}",css):
        for u in re.findall(r"url\(['\"]?([^)'\"]+)",b):
            if u.startswith(('http','data:')): continue
            if os.path.basename(u.split('?')[0]).replace('%5B','[').replace('%5D',']') not in names: m.append(os.path.basename(u))
    if m: miss[s]=sorted(set(m))
    else: ok+=1
print('styles with all declared font files present:',ok,'; still missing:',len(miss))
for k,v in miss.items(): print(k,v[:5])
json.dump(miss,open('/workspace/anim-kits/logs/lemo-font-missing.json','w'))
