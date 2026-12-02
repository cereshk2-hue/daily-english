# 넘치는 칸만 ★ 없는 마지막 항목부터 하나씩 빼고 다시 렌더 (반복)
import sys, subprocess, importlib, re, json
sys.path.insert(0,'/home/claude/srcrepo/print/js1cheat')
mod, school = sys.argv[1], sys.argv[2:]   # school args for make.py (e.g. ag1) or []
path='/home/claude/srcrepo/print/js1cheat/%s.py' % mod
def load():
    src=open(path).read(); ns={}; exec(src, ns); return src, ns['X']
def dump(src, X):
    head=src[:src.index('X = {')]
    body='X = {\n' + ''.join(' %r: [\n%s],\n' % (k, ''.join('    (%r, %r),\n' % (a,b) for a,b in v)) for k,v in X.items()) + '}\n'
    open(path,'w').write(head+body)
for it in range(12):
    out=subprocess.run(['python3','make.py','gram']+school+['wide'],cwd='/home/claude/srcrepo/print/js1cheat',capture_output=True,text=True).stdout
    ov=json.loads(out.strip().split('\n')[-1].split('overflow ')[1])
    print('round',it,ov)
    if not ov: break
    src,X=load(); keys=list(X.keys())
    # make.py 칸 순서 = C 순서 → 모듈 C
    if school and school[0] in ('ag1','ag2','jd1','dj2'): order=[c['no'] for c in importlib.import_module(school[0]).C]
    elif school and school[0]=='js2': order=[c['no'] for c in importlib.import_module('data2').C]
    else: order=[c['no'] for c in importlib.import_module('data').C]
    for idx,px in ov:
        no=order[idx]; v=X.get(no)
        if not v or len(v)<=2: continue
        n=1 if px<15 else 2
        for _ in range(n):
            cand=[i for i,(a,b) in enumerate(v) if '★' not in b] or list(range(len(v)))
            if len(v)>2: v.pop(cand[-1])
    dump(src,X)
