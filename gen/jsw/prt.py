# 학교 프린트 문장 목록(대조용): 중산중1 print/m1gw/inv.py · 중산중2 print/m2jgw/ws.py · 심학중1 print/m1sgw/ws.py (A 예문 + C 정답)
import sys, re
sys.path.insert(0, '/home/claude/srcrepo/print/m1gw'); import inv
def _ws(f):
    src = open(f).read(); src = src[:src.index('def L(')] if 'def L(' in src else src
    ns = {}; exec(compile(src, f, 'exec'), ns); out = set()
    for t in ns['T']:
        for a in t[4]: out.add(a[2] if len(a) > 2 else a)
        for c in t[5]: out.add(c[2] if len(c) > 2 else str(c))
        for c in t[6]:
            if len(c) > 2: out.update(re.split(r'\s*\(\d\)\s*', c[2]))
    return {re.sub(r'\s+', ' ', x).strip() for x in out if x}
P1 = {e for v in inv.INV.values() for e, ko, h in v}
P2 = _ws('/home/claude/srcrepo/print/m2jgw/ws.py')
P3 = _ws('/home/claude/srcrepo/print/m1sgw/ws.py')
def inp(S, *ss):
    blob = ' || '.join(S)
    for s in ss:
        s2 = re.sub(r'<[^>]+>', '', s).replace('(that) ', 'that ')
        if s2 not in S and s2 not in blob and s2.replace('that ', '') not in blob: raise SystemExit('NOT IN PRINT: ' + s2)
