import re,json
from vocab import ALL,S
from swaps import SW
TXT={3:[],4:[]}
for k in ['d1','d2','d3']: TXT[3]+= [r[1] for r in S[k]['passage'] if len(r[1])>3]
for k in ['p1','p2','p3','p4']: TXT[4]+= [r[1] for r in S[k]['passage'] if len(r[1])>3]
VV={(v['L'],v['w']):v for v in ALL}
SENT={}
for L,w,surf,sb,ss,ab,as_ in SW:
    v=VV[(L,w)]
    assert sb in v['syn'],(w,sb,v['syn'])
    if ab: assert ab in v['ant'],(w,ab,v['ant'])
    hits=[s for s in TXT[L] if re.search(r'(?<![A-Za-z])'+re.escape(surf)+r'(?![A-Za-z])',s)]
    assert hits,(w,surf)
    SENT[(L,w)]=hits[0]
    if len(hits)>1: print('multi',w,len(hits))
print(len(SW),'ok')
done={(L,w) for L,w,*_ in SW}
print('B:',[v['w'] for v in ALL if (v['L'],v['w']) not in done])
