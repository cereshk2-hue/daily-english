import json, re, subprocess
W = '/home/claude/work/jdgc/'
d = json.load(open(W + 'items.json'))
S = lambda o: o['tag'] and re.fullmatch(r'[34]과|3, ?4과|3,4과', o['tag'])
inr = [dict(o, k=i) for i, o in enumerate(d) if S(o)]
js = subprocess.run(['node', '-e', "global.window={};require('/home/claude/proj/data/h1-ne-min-L3.js');console.log(JSON.stringify(window.PKG.tests.find(t=>t.id=='jd-gc2').items))"], capture_output=True, text=True).stdout
G = json.loads(js)
def toks(s): return re.findall(r"[a-z']+|[가-힣]+", re.sub(r'<[^>]+>', ' ', s.lower()))
def sh(s, n=5):
    t = toks(s); return {' '.join(t[i:i + n]) for i in range(len(t) - n + 1)}
res = {}
for o in inr:
    so = sh(o['stem'] + ' ' + o['opts'] + ' ' + o['body'])
    best = None
    for g in G:
        sg = sh(g['stem'] + ' ' + ' '.join(g.get('opts', [])) + ' ' + json.dumps(g.get('blanks', ''), ensure_ascii=False))
        if not sg or not so: continue
        ov = len(so & sg) / min(len(so), len(sg))
        same_school = g['src'].split(' ·')[0].replace('고', '') in o['school']
        if same_school and (best is None or ov > best[0]): best = (ov, g['n'])
    res[o['k']] = best
    if best and best[0] > 0.25: print('DUP gc2', o['f'], o['school'], o['stem'][:50], '→', best)
json.dump({k: v for k, v in res.items()}, open(W + 'gc2dup.json', 'w'))
# s11 vs s15
a = [o for o in inr if o['f'] == 's11']; b = [o for o in inr if o['f'] == 's15']
for x, y in zip(a, b): print('s11/15', x['stem'][:40], '|', y['stem'][:40], len(sh(x['body']+x['opts']) & sh(y['body']+y['opts'])))
