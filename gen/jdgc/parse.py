# 12/01 저동고1 능률(민) 3·4과 기출 15개교 hwp 텍스트 → 문항(JSON)
import re, json, glob, os, sys
W = '/home/claude/work/jdgc/'
QS = re.compile(r'^\s*(다음|윗글|위 |위의|밑줄|빈칸|주어진|아래|대화|글의|본문|<보기>|\(\d\)|What|Which|Why|How|According).*(\?|것은|쓰시오|고르시오|답하시오|완성하시오|하시오|작성하시오|적으시오|수정하시오|영작하시오|배열하시오|고치시오|서술하시오|채우시오)[.]?\s*(\[[^\]]*\])?\s*$')
out = []
for f in sorted(glob.glob(W + 's*.txt'), key=lambda x: int(re.search(r's(\d+)', x).group(1))):
    t = open(f, encoding='utf-8').read(); L = t.split('\n')
    sc = re.search(r'기말(?:기출)? (\S+)', t).group(1)
    i = next(k for k, l in enumerate(L) if l.startswith('부교재')) + 1
    end = next((k for k in range(len(L) - 1, 0, -1) if L[k].strip() == '정답'), len(L)) - 1
    L = L[i:end]
    blocks = []; cur = None
    for l in L:
        if (QS.match(l) or re.match(r'^\s*(다음|윗글|주어진|위 )[^\n]*시오[^\n]*\[[^\]]+\]\s*$', l)) and len(l) < 260: cur = {'head': l.strip(), 'lines': []}; blocks.append(cur)
        elif cur is not None: cur['lines'].append(l.rstrip())
    grp = None
    for b in blocks:
        m = re.search(r'\[([^\]]+)\]\s*$', b['head']); tg = m.group(1) if m else None
        isgrp = '물음에 답하시오' in b['head'] and b['head'].startswith('다음')
        if isgrp: grp = {'head': b['head'], 'text': '\n'.join(b['lines']).strip(), 'tag': tg}; continue
        if tg is None and grp is not None: g = grp; tg = grp['tag']
        else:
            g = None
            if tg is not None: grp = None
        ls = b['lines']; k = 0
        while k < len(ls) and not ls[k].strip(): k += 1
        ans = ls[k].strip() if k < len(ls) else ''
        rest = ls[k + 1:]
        mc = bool(re.match(r'^[①②③④⑤]+$', ans))
        oi = next((j for j, x in enumerate(rest) if x.strip().startswith('①')), None) if mc else None
        out.append({'f': os.path.basename(f)[:-4], 'school': sc, 'tag': tg, 'stem': b['head'], 'ans': ans, 'mc': mc,
                    'body': '\n'.join(rest[:oi] if oi is not None else rest).strip('\n'), 'opts': '\n'.join(rest[oi:]) if oi is not None else '', 'group': g})
json.dump(out, open(W + 'items.json', 'w'), ensure_ascii=False, indent=1)
from collections import Counter
inr = [o for o in out if o['tag'] and re.fullmatch(r'[34]과|3, ?4과|3,4과', o['tag'])]
print(len(out), 'in-scope', len(inr), 'mc', sum(o['mc'] for o in inr))
print(Counter(o['f'] for o in inr))
print(Counter(o['tag'] for o in out))
