import json,re,subprocess,os,sys
LIB='/workspace/anim-kits/lemo-opuscar'
miss=json.load(open('/workspace/anim-kits/logs/lemo-font-missing.json'))
for s in miss:
    d=f'{LIB}/styles/{s}/demo'; lines=open(d+'/build.sh',encoding='utf8').read().split('\n')
    pre=[l for l in lines if re.match(r'^\s*(GF|G|R|F|EMS|UA)=',l)]
    start=None
    for i,l in enumerate(lines):
        if (re.match(r'^\s*#.*fonts?\b',l,re.I) or re.match(r'^(GF|G|R)=',l)) and not l.startswith('#!'):
            start=i;break
    if start is None: print('NOBLOCK',s,flush=True); continue
    j=start
    while j<len(lines) and lines[j].strip()!='': j+=1
    block='\n'.join(lines[start:j])
    script=f'set -e\nHERE={d}\nLIB={LIB}\nPY={LIB}/.venv/bin/python\nVPY=$PY\nMPY=$PY\nDPY=$PY\nmkdir -p "$HERE/fonts/src" "$HERE/stills" "$HERE/out"\ncd "$LIB"\n'+'\n'.join(pre)+'\n'+block+'\n'
    try:
        r=subprocess.run(['bash','-c',script],capture_output=True,text=True,timeout=900)
        print(s,'rc',r.returncode,(r.stderr or r.stdout).strip().split('\n')[-1][:160],flush=True)
    except Exception as e: print(s,'EXC',e,flush=True)
print('INLINE_DONE',flush=True)
