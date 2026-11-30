import json,re,sys
sys.path.insert(0,'/home/claude/srcrepo/gen')
S=json.load(open('/home/claude/srcrepo/gen/djfin/src.json'))
TB=json.load(open('/home/claude/srcrepo/gen/daejin_tables.json'))[0][1:]
from oh4v.table import T as T4
def parse(days):
    out=[]
    for k in days:
        for r in S[k]['passage'][1:]:
            m=re.match(r'(\d+)\. (.+)',r[1]); no=int(m.group(1)); w=m.group(2)
            parts=[p.strip() for p in r[2].split('|')]
            mean=parts[0]; syn=[];ant=[];note=[]
            for p in parts[1:]:
                if p.startswith('='): syn=[x.strip() for x in p[1:].split(',')]
                elif p.startswith('↔'): ant=[x.strip() for x in p[1:].split(',')]
                else: note.append(p)
            out.append(dict(no=no,w=w,mean=mean,syn=syn,ant=ant,note=' / '.join(note)))
    return out
V3=parse(['v1','v2','v3','v4']); V4=parse(['w1','w2','w3','w4'])
for v,t in zip(V3,TB):
    assert int(t[0])==v['no']
    v['emph']=('**' in ''.join(t) or '°' in ''.join(t))
for v,t in zip(V4,T4):
    assert t[0]==v['no']; v['emph']=bool(t[5])
for v in V3: v['L']=3
for v in V4: v['L']=4
ALL=V3+V4
def tier(v):
    if v['syn'] and v['ant']: return 'S'
    if v['syn'] and v['emph']: return 'A'
    return 'B'
for v in ALL: v['tier']=tier(v)
if __name__=='__main__':
    for t in 'SAB':
        L=[v for v in ALL if v['tier']==t]; print(t,len(L),[('%d-%s'%(v['L'],v['w'])) for v in L])
