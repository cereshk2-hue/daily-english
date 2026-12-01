# 12/1 교과서 지문(어법·순서·삽입·요지·요약·일치·묶음 지문 포함)에 어휘 프린트 유의어 일괄 적용
#  - swaps.py의 '본문 문장 + 표면형 → 유의어 표면형'만 씀(문장 전체가 그대로 있을 때만 → 문맥·문법 검증된 짝)
#  - <u>밑줄</u>·<b>네모</b> 안, ⓐ~ⓕ 선지 문장, → 요약문은 건드리지 않음
import re, sys
sys.path.insert(0, '/home/claude/srcrepo/gen/djfin')
from vdays import ENT, split, rx
PROT = re.compile(r'<u>.*?</u>|<b>.*?</b>|<p>ⓐ.*?</p>|<p>ⓑ.*?</p>|<p>ⓒ.*?</p>|<p>ⓓ.*?</p>|<p>ⓔ.*?</p>|<p>ⓕ.*?</p>|→ [^<]*', re.S)
SKIP = {'ideal', 'meanwhile', 'discard', 'compare', 'preference', 'informed', 'spare', 'innovative'}   # 12/1 2차 검수: 시험 지문에선 어색한 짝 제외   # an ideal → an optimal(문맥 OK지만 1차 미출제), Meanwhile은 삽입 단서라 그대로
def swap_text(s, log, skipw=()):
    keep = []
    def m(mo): keep.append(mo.group(0)); return '\x01%d\x02' % (len(keep) - 1)
    t = PROT.sub(m, s)
    for e in ENT:
        if e['w'] in SKIP or e['w'] in skipw: continue
        sent = e['sent']; mo = rx(e['surf']).search(sent); a, b = mo.start(), mo.end()
        done = False
        for w in (40, 25, 15, 9):   # 표면형 앞뒤 문맥이 그대로 있으면(밑줄이 문장 일부를 가려도) 바꿈
            ctx = sent[max(0, a - w):min(len(sent), b + w)]
            if len(ctx) < len(e['surf']) + 12 or t.count(ctx) != 1: continue
            t = t.replace(ctx, ctx.replace(sent[a:b], e['ss'], 1) if ctx.count(sent[a:b]) == 1 else ctx, 1)
            if ctx.count(sent[a:b]) == 1: log.append((e['w'], e['surf'], e['ss'])); done = True
            break
    return re.sub('\x01(\\d+)\x02', lambda mo: keep[int(mo.group(1))], t)
def apply(I, skip_by_src={}):
    rep = []
    nxt = None
    for idx, x in enumerate(I):
        src = x.get('src') or next((y.get('src') for y in I[idx + 1:] if y.get('src')), '')
        if not (src.startswith('3과') or src.startswith('4과')): continue
        log = []
        x['body'] = swap_text(x['body'], log, skip_by_src.get(src, ()))
        if log: rep.append((idx, x['t'], src, log))
    return rep
