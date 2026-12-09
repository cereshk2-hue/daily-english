# 12/9 대진고2 징검다리 워크시트 + 정답  python3 build_bridge.py
import sys, re, html, random
sys.path.insert(0, '/home/claude/srcrepo/print/js2last'); sys.path.insert(0, '/home/claude/srcrepo/print/djws')
import lastlib2 as L
from data import P
from bridge import B
E = html.escape; D = L.days('h2-ne-oh-L3'); KO = 'ⓐⓑⓒⓓⓔⓕⓖⓗ'
N = lambda c: c.replace('— / ', '—').replace(' / ', ' ')
def src(q): return ' '.join(r[1] for r in D[q]['passage'] if r[0] != '#')
def ko_of(q, en):
    for r in D[q]['passage']:
        if N(en) in r[1] or r[1] in N(en): return r[2]
    return ''
for p in P:
    b = B[p['n']]; s = src(p['q'])
    for c in b['ch']: assert N(c) in s, (p['n'], c)
    for c, w in b['cz']: assert c in s and re.search(r'\b%s\b' % re.escape(w), c), (p['n'], c)
    assert len(b['hn']) == 4 and len(b['fr']) == 2
    for f, (cond, model, alt) in zip(b['fr'], p['tr']):
        fp = re.sub(r'[{}]', '', f); assert fp in re.sub(r' ?\([^)]*\)', '', model) or fp in alt, (p['n'], fp)
W = lambda n=22: '<span style="display:inline-block;min-width:%dmm;border-bottom:1px solid #333">&nbsp;</span>' % n
def frame(f, key):
    return re.sub(r'\{([^}]+)\}', (lambda m: '<b class="ok"><u>%s</u></b>' % E(m.group(1))) if key else (lambda m: W(max(14, len(m.group(1)) * 2.4))), E(f).replace('{', '{').replace('}', '}'))
def first(sent, words, key):
    for w in words: sent = re.sub(r'\b%s\b' % re.escape(w), ('<b class="ok"><u>%s</u></b>' % w) if key else (w[0] + W(len(w) * 2)), sent, count=1)
    return sent
def page(p, key):
    b = B[p['n']]; rnd = random.Random(p['n']); vo = p['vo']; order = list(range(len(vo))); rnd.shuffle(order)
    h = L.top('%s번 징검다리 워크시트 · %s%s' % (p['n'], p['topic'], ' — 정답' if key else ''), '학습 프린트 → <b>징검다리</b> → 학교 확인학습 &nbsp; 번호 ____ 이름 ______')
    s1 = '<h3>STEP 1 어휘 예열 — 알맞은 뜻의 기호를 쓰세요</h3><div class="mini" style="margin-bottom:1mm">' + ' &nbsp; '.join('%s %s' % (KO[j], E(vo[i][1])) for j, i in enumerate(order)) + '</div><table class="mini"><tr>' + ''.join(
        '<td><b class="en" style="font-size:9.2pt">%s</b><br>%s</td>' % (E(w), ('<b class="ok">%s</b>' % KO[order.index(i)]) if key else '( &nbsp; &nbsp; )') for i, (w, k) in enumerate(vo)) + '</tr></table>'
    s2 = '<h3>STEP 2 끊어 읽기 — 의미 단위(/)마다 우리말로 옮기세요</h3>' + ''.join('<div style="margin:.8mm 0"><span class="en">%s</span>%s</div>' % (E(c).replace('— / ', '— <b style="color:#c2410c">/</b> ').replace(' / ', ' <b style="color:#c2410c">/</b> '), '<span class="ko" style="color:#15803d">%s</span>' % E(ko_of(p['q'], c)) if key else '<div style="border-bottom:1px solid #999;height:6mm"></div><div style="border-bottom:1px solid #999;height:6mm"></div>') for c in b['ch'])
    s3 = '<h3>STEP 3 내용 빈칸 — 첫 글자를 보고 본문 낱말을 쓰세요</h3>' + ''.join('<div style="margin:.6mm 0">(%d) <span class="en">… %s …</span></div>' % (i + 1, first(E(c), [w], key)) for i, (c, w) in enumerate(b['cz']))
    s4 = '<h3>STEP 4 어법 감 잡기 — 힌트를 읽고 고르세요</h3>' + ''.join('<div style="margin:.6mm 0">(%d) <span class="en">%s</span><br><span class="ko">💡 %s</span></div>' % (i + 1, re.sub(r'\[([^\]]+)\]', lambda m: '[ %s ]' % ' / '.join(('<b class="ok">%s</b>' % E(o.strip())) if (key and o.strip() == a) else E(o.strip()) for o in m.group(1).split('/')), E(s)), E(hn)) for i, ((s, a, r), hn) in enumerate(zip(p['gr'], b['hn'])))
    s5 = '<h3>STEP 5 전환 공식 채우기 — 빈칸에 알맞은 말을 쓰세요</h3>' + ''.join('<div style="margin:.8mm 0">(%d) <span class="mini">조건: %s</span><br><span class="en">%s</span></div>' % (i + 1, E(cond), frame(f, key)) for i, (f, (cond, m, a)) in enumerate(zip(b['fr'], p['tr'])))
    s6 = '<h3>STEP 6 요약 미리 보기 — 첫 글자를 보고 완성하세요 (보기 없이!)</h3><div class="en">%s</div>' % first(E(p['sm'][3]), p['sm'][1], key)
    return h + s1 + s2 + s3 + s4 + s5 + s6 + '<div class="box mini" style="margin-top:2mm">✔ 다 했으면 → 학교 <b>%s번 확인학습</b>으로! (STEP 3 = 1번 내용 확인 · STEP 4 = 2번 어법 · STEP 5 = 3번 전환 · STEP 6 = 4번 요약)</div>' % p['n']
L.render([page(p, 0) for p in P], '대진고2_징검다리_워크시트', '대진고2 징검다리 워크시트')
L.render([page(p, 1) for p in P], '대진고2_징검다리_워크시트_정답', '대진고2 징검다리 워크시트 정답')
print('ok')
