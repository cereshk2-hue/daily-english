# 12/6 중산고1 시험 전날 '딱 1시간' 혼자 하는 마무리지 — 선생님 없이 학생이 순서대로 풀고 스스로 채점
# A 시험 말 ↔ 원문 짝짓기 20 (1·2회 정답) / B 24지문 방향 고르기(진짜 vs 함정, data.SUM) / C 내일 들고 갈 3가지 / 맨 뒤 정답
import sys, random, html, os, ast
sys.path.insert(0, '/home/claude/srcrepo/gen/ham'); sys.path.insert(0, '/home/claude/srcrepo/print/js1cheat')
import items2, items3, data, re
TAG = lambda x: re.sub(r'<[^>]+>', '', x)
CIR = lambda x: x.replace('❶❷', '1·2').replace('❹❺', '4·5').replace('❸', '3')
E = lambda s: html.escape(s, quote=False)
OUT = '/home/claude/out/js1hour'; os.makedirs(OUT, exist_ok=True)
rnd = random.Random(1206)
pool = [(t[0], t[1], t[2][t[3]]) for t in items2.JS1] + [(t[0], t[1], t[2][t[3]]) for t in items3.JS1B]
rnd.shuffle(pool); A = pool[:20]
letters = 'ABCDEFGHIJKLMNOPQRST'
right = list(range(20)); rnd.shuffle(right)          # right[pos] = A 인덱스
keyA = {i: letters[right.index(i)] for i in range(20)}
rowsA = ''.join('<tr><td class="n">%d</td><td class="x">%s</td><td class="bx"></td><td class="g">%s</td><td class="o">%s <span class="s">(%s)</span></td></tr>'
                % (i + 1, E(A[i][2].rstrip('.')), letters[p], E(A[right[p]][1]), CIR(A[right[p]][0])) for p, i in zip(range(20), range(20)))
B = []
for c in data.C:
    trap, real = [TAG(x) for x in data.SUM[c['no']]]
    o = [('real', real), ('trap', trap)]; rnd.shuffle(o)
    B.append((c['no'], c['ty'], o))
lab = lambda no: CIR(('YBM ' + no) if '과' in no else ('9월 ' + no))
rowsB = ''.join('<tr><td class="n">%d</td><td class="nm">%s<br><i>%s</i></td><td>① %s</td><td>② %s</td><td class="bx"></td></tr>' % (k + 1, lab(no), ty, o[0][1], o[1][1]) for k, (no, ty, o) in enumerate(B))
keyB = ['①' if o[0][0] == 'real' else '②' for no, ty, o in B]
CSS = '''@page { size: A4; margin: 11mm 11mm 12mm; @bottom-center { content: counter(page) ' / ' counter(pages); font-size: 8pt } }
body { font-family: 'Noto Sans CJK KR', sans-serif; font-size: 9.6pt; color: #111; line-height: 1.4 }
h1 { font-size: 17pt; margin: 0 0 2mm; border-bottom: 2.5px solid #111; padding-bottom: 1.5mm } h1 b { color: #c2410c } h2 { font-size: 12.5pt; margin: 0 0 1.5mm } h2 b { color: #c2410c }
.pb { page-break-before: always } .sub { color: #555; font-size: 9pt; margin-bottom: 3mm }
.plan { width: 100%; border-collapse: collapse; margin: 2mm 0 4mm } .plan td { border: 1.5px solid #222; padding: 3mm; font-size: 11pt } .plan td:first-child { width: 22%; font-weight: 800; text-align: center; background: #fff7ed } .plan td:last-child { width: 10%; text-align: center; font-size: 15pt }
table.t { width: 100%; border-collapse: collapse } .t td, .t th { border: 1px solid #bbb; padding: 1.3mm 1.8mm; vertical-align: middle } .t th { background: #f3f4f6; font-size: 8.8pt }
.n { width: 6mm; text-align: center; font-weight: 700 } .bx { width: 11mm; background: #fffbe6 } .x { font-family: 'Noto Serif', serif; font-weight: 700; color: #9a3412; width: 40% } .g { width: 6mm; text-align: center; font-weight: 800 } .o { font-family: 'Noto Serif', serif; color: #374151 } .s { font-family: 'Noto Sans CJK KR'; font-size: 7.5pt; color: #888 }
.nm { width: 15mm; font-weight: 700; white-space: nowrap } .nm i { font-weight: 400; font-style: normal; color: #777; font-size: 7.5pt } .bT td { font-size: 8.8pt }
.box { border: 2px solid #c2410c; border-radius: 3mm; padding: 3mm 4mm; margin-bottom: 3mm; background: #fff7ed } .box li { margin: 1.2mm 0; font-size: 11pt }
.key { font-size: 10pt; line-height: 1.9 } .key b { color: #c2410c }'''
P0 = '''<h1>중산고1 내일 시험 — <b>딱 1시간</b> 마무리</h1><div class="sub">혼자서 순서대로 하고, 맨 뒤 정답으로 스스로 채점해요. 다 하면 끝! 오늘은 일찍 자기.</div>
<table class="plan"><tr><td>① 15분</td><td><b>A. 시험 말 ↔ 원문 짝짓기 20개</b><br>오늘 푼 1·2회의 정답(어려운 시험 말)이 본문의 어느 구절인지 연결하기</td><td>□</td></tr>
<tr><td>② 25분</td><td><b>B. 24지문 방향 고르기</b><br>지문마다 '진짜 하고 싶은 말' 고르기 — 함정은 본문 단어를 쓰지만 방향이 틀린 말</td><td>□</td></tr>
<tr><td>③ 10분</td><td><b>채점</b> (맨 뒤 정답) → 틀린 것만 본문에서 그 문장 다시 찾아 밑줄</td><td>□</td></tr>
<tr><td>④ 10분</td><td><b>C. 내일 들고 갈 3가지</b> 읽고 끝</td><td>□</td></tr></table>
<div class="box"><b>C. 내일 들고 갈 3가지</b><ol>
<li><b>본문 단어가 많은 선지는 의심!</b> 정답은 본문을 어려운 말로 <b>바꿔 말한</b> 선지예요.</li>
<li><b>선지 보기 전에 방향(+ / −)부터.</b> 첫 두 줄 + However·But 뒤를 읽고 한 마디로 정하기.</li>
<li><b>2분 넘으면 ☆ 표시하고 넘어가기 · 47분에 무조건 마킹 시작.</b> 뒤쪽 문제가 배점이 커요.</li></ol></div>'''
P1 = '<h2 class="pb">A. 시험 말 ↔ 원문 짝짓기 <b>(15분)</b></h2><div class="sub">왼쪽 시험 말(1~20)과 같은 뜻인 오른쪽 원문 구절(A~T)을 찾아 노란 칸에 알파벳을 써요. 괄호 안은 지문 번호.</div><table class="t"><tr><th></th><th>시험 말 (1·2회 정답)</th><th>답</th><th></th><th>원문 구절</th></tr>' + rowsA + '</table>'
P2 = '<h2 class="pb">B. 24지문 방향 고르기 <b>(25분)</b></h2><div class="sub">지문마다 필자가 진짜 하고 싶은 말을 ①·② 중에서 골라 노란 칸에 써요. 하나는 본문 단어를 쓰지만 방향이 틀린 함정!</div><table class="t bT"><tr><th></th><th>지문</th><th>①</th><th>②</th><th>답</th></tr>' + rowsB + '</table>'
P3 = ('<h2 class="pb">정답 — 스스로 채점</h2><div class="key"><p><b>A.</b> ' + ' · '.join('%d %s' % (i + 1, keyA[i]) for i in range(20)) + '</p>'
      '<p><b>B.</b> ' + ' · '.join('%d %s' % (k + 1, x) for k, x in enumerate(keyB)) + '</p>'
      '<p>틀린 것은 본문에서 그 문장을 찾아 밑줄 → 오늘은 여기까지! 내일은 C의 3가지만 다시 보고 들어가요.</p></div>')
doc = '<!doctype html><html><head><meta charset="utf-8"><style>%s</style></head><body>%s%s%s%s</body></html>' % (CSS, P0, P1, P2, P3)
hp = OUT + '/hour.html'; open(hp, 'w', encoding='utf-8').write(doc)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(); pg.goto('file://' + hp); pg.wait_for_timeout(600)
    pg.pdf(path=OUT + '/중산고1_시험전날_딱1시간_마무리지.pdf', format='A4', prefer_css_page_size=True, print_background=True); b.close()
print('ok', keyB.count('①'), keyB.count('②'))
