# 12/9 대진고2 확인학습 정답지 + 학습 프린트  python3 build.py
import sys, re, html
sys.path.insert(0, '/home/claude/srcrepo/print/js2last'); sys.path.insert(0, '/home/claude/srcrepo/print/djws')
import lastlib2 as L
from data import P
E = html.escape; D = L.days('h2-ne-oh-L3'); CN = '①②③④⑤⑥⑦⑧⑨⑩'
def choice(s, ans):  # [a / b] → 정답 굵게
    return re.sub(r'\[([^\]]+)\]', lambda m: '[%s]' % ' / '.join('<b class="ok">%s</b>' % E(o.strip()) if o.strip() == ans else '<s style="color:#999">%s</s>' % E(o.strip()) for o in m.group(1).split('/')), E(s))
# ── 정답지
def key(p):
    ox = ''.join('<tr><td class="num">(%d)</td><td class="en">%s</td><td class="%s" style="text-align:center;font-weight:700">%s</td><td class="mini">%s</td></tr>' % (i + 1, E(s), 'ok' if a == 'O' else 'trap', a, E(c)) for i, (s, a, c) in enumerate(p['ox']))
    xs = [str(i + 1) for i, x in enumerate(p['ox']) if x[1] == 'X']
    gr = ''.join('<tr><td class="num">(%d)</td><td class="en">%s</td><td class="mini">%s</td></tr>' % (i + 1, choice(s, a), E(r)) for i, (s, a, r) in enumerate(p['gr']))
    tr = ''.join('<tr><td class="num">(%d)</td><td class="mini" style="width:22%%">%s</td><td class="en"><b>%s</b>%s</td></tr>' % (i + 1, E(c), E(m), '<span class="ko">허용 ▶ %s</span>' % E(a) if a else '') for i, (c, m, a) in enumerate(p['tr']))
    sm = p['sm']
    return ('<div style="break-inside:avoid;margin-bottom:3mm"><h2>%s번 확인학습 · %s</h2>' % (p['n'], E(p['topic'])) +
            '<h3>1 내용 확인 — 틀린 문장 %s번</h3><table>%s</table>' % (', '.join(xs), ox) +
            '<h3>2 어법 선택</h3><table>%s</table>' % gr + '<h3>3 문장 전환 (모범 답안)</h3><table>%s</table>' % tr +
            '<h3>4 요약 완성</h3><div class="box mini" style="margin:0">(1) <b>%s</b> (2) <b>%s</b> (3) <b>%s</b> · 쓰지 않는 단어: %s<br><span class="en" style="font-size:9.4pt">%s</span></div></div>' % (sm[1][0], sm[1][1], sm[1][2], sm[2], E(sm[3])))
KP = [L.top('대진고2 10월 모의고사 확인학습 — 정답과 해설', '학교 학습지 21·23·24·30·31·32·34·37·39·40·41~42번') + ''.join(key(p) for p in P)]
L.render(KP, '대진고2_확인학습_정답과해설', '대진고2 확인학습 정답과 해설')
# ── 학습 프린트
def study(p):
    hl = [(h, CN[i]) for i, h in enumerate(p['hl'])]
    head = L.top('대진고2 시험 대비 · %s번 %s' % (p['n'], p['topic']), '학교 확인학습 완벽 대비 · 형광펜 = 학습지 출제 포인트')
    gist = '<div class="box" style="margin:0 0 1.6mm"><b>한 줄 요지</b> %s</div>' % E(p['gist'])
    gr = '<div class="box mini" style="border-color:#1d4ed8"><h3 style="margin-top:0;color:#1d4ed8">어법 포인트 (학습지 2번)</h3>' + ''.join('<div style="margin:.5mm 0">• <span class="en" style="font-size:9.4pt">%s</span><br><span class="ko">▶ %s</span></div>' % (choice(s, a), E(r)) for s, a, r in p['gr']) + '</div>'
    tr = '<div class="box mini" style="border-color:#15803d"><h3 style="margin-top:0;color:#15803d">문장 전환 공식 (학습지 3번)</h3>' + ''.join('<div style="margin:.5mm 0">• <b>%s</b><br><span class="en" style="font-size:9.4pt">%s</span></div>' % (E(c), E(m)) for c, m, a in p['tr']) + '</div>'
    ox = '<div class="box mini"><h3 style="margin-top:0">내용 함정 (학습지 1번)</h3>' + ''.join('<div style="margin:.5mm 0"><span class="trap">✘</span> <span class="en" style="font-size:9.2pt">%s</span><br><span class="ok">✔ %s</span></div>' % (E(s), E(c)) for s, a, c in p['ox'] if a == 'X') + '</div>'
    sm = '<div class="box mini" style="border-color:#7c3aed"><h3 style="margin-top:0;color:#7c3aed">요약문 (학습지 4번 완성본)</h3><span class="en" style="font-size:9.4pt">%s</span><br>빈칸: <b>%s</b> · 함정 단어: %s</div>' % (E(p['sm'][3]), ' / '.join(p['sm'][1]), p['sm'][2])
    vo = '<table class="mini"><tr>%s</tr></table>' % ''.join('<td><b class="en" style="font-size:9.2pt">%s</b><br>%s</td>' % (E(w), E(k)) for w, k in p['vo'])
    return head + gist + L.body(D, [p['q']], hl, cols=False) + '<div class="two" style="margin-top:1.5mm">' + gr + tr + ox + sm + '</div><h3>핵심 어휘</h3>' + vo
L.render([study(p) for p in P], '대진고2_10월모의_확인학습_대비_프린트', '대진고2 확인학습 대비 프린트')
print('ok')
