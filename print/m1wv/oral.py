# 12/3 중산중1 5·6·7과 오럴 테스트 뽑기 세트 (선생님: 내일 oral test, 뽑기용 문항)
# A 대화 역할극 15장(학생 대사는 우리말만, 선생님 대사는 영어) · B ★ 문장 27장(우리말 → 영어로) · C 본문 질문 15장(영어로 묻고 답)
# + 선생님용 정답지 + 채점표. 대화·★ 문장은 앱 데이터 / 원문판 HTML(l5b·l6·l7)에서 그대로 → 원문 그대로
import json, subprocess, html, os, re
from bs4 import BeautifulSoup
P = json.loads(subprocess.check_output(['node', '-e', "global.window={};require('/home/claude/proj/data/m1-donga-yoon-L6.js');process.stdout.write(JSON.stringify(window.PKG))"]))
D = {d['id']: d['passage'] for d in P['days']}
E = lambda s: html.escape(s, quote=False)
OUT = '/home/claude/out/m1wv/'
TEXT = ' '.join(r[1] for d in P['days'] if d['id'] in ('c5a', 'c5b', 'L5a', 'L5b', 'c6a', 'c6b', 'd1', 'd2', 'c7a', 'c7b', 'd3', 'd4') for r in d['passage'])
# 대화마다 학생 역할(핵심 표현이 많은 쪽)
ROLE = {'5과 대화 1': 'W', '5과 대화 2': 'M', '5과 대화 3': 'W', '5과 대화 4': 'W', '5과 대화 5': 'M',
        '6과 대화 1': 'W', '6과 대화 2': 'M', '6과 대화 3': 'W', '6과 대화 4': 'G', '6과 대화 5': 'Yuna',
        '7과 대화 1': 'B', '7과 대화 2': 'B', '7과 대화 3': 'B', '7과 대화 4': 'B', '7과 대화 5': 'G'}
A = []
for pid in ('c5a', 'c5b', 'c6a', 'c6b', 'c7a', 'c7b'):
    cur = None
    for sp, en, ko in D[pid]:
        if sp == '#':
            cur = {'t': en, 'key': en.split(' · ')[0], 'lines': []}; A.append(cur); continue
        cur['lines'].append((sp, en, ko))
for a in A:
    a['me'] = ROLE[a['key']]; assert any(sp == a['me'] for sp, _, _ in a['lines']), a['key']
assert len(A) == 15
B = []
for no, f in (('5', 'l5b.html'), ('6', 'l6.html'), ('7', 'l7.html')):
    s = BeautifulSoup(open(OUT + f, encoding='utf-8').read(), 'html.parser')
    for li in s.select('.box.must li'):
        en = li.select_one('.en').get_text(); ko = li.select_one('.ko'); ko.select_one('.tg').decompose()
        assert en in TEXT, en
        B.append((no, ko.get_text().strip(), en))
assert len(B) == 27
C = [  # (과, 질문, 모범 답, 본문 근거)
 ('5', 'Where did someone throw a cake at the Monalisa?', 'In the Botero Museum (in Bogota, Colombia).', 'in the Botero Museum in Bogota, Colombia'),
 ('5', 'How many eyewitnesses were there?', 'There were four (eyewitnesses).', 'There were four eyewitnesses.'),
 ('5', "What fell off the old man's head?", 'His wig (fell off his head).', 'It was his wig.'),
 ('5', 'Where was the cake box from?', "It was from Camila's Bakery.", "The box was from Camila's Bakery."),
 ('5', 'Who threw the cake at the Monalisa?', 'Larry Johnson (threw it).', 'Larry Johnson'),
 ('6', 'What did Olivia make out of the leftovers?', 'She made a nice lunch (out of them).', 'I made a nice lunch out of them.'),
 ('6', 'Why did Domingo want to buy a new bag?', 'Because his dog tore his bag.', 'My dog tore my bag.'),
 ('6', 'What did Emma take to her favorite restaurant?', 'A reusable container.', 'with a reusable container'),
 ('6', 'What did Minsu get in return?', 'He got some points.', 'I got some points in return.'),
 ('6', 'What can Minsu do with the points?', 'He can use them like money.', 'I can use them like money.'),
 ('7', 'What is the movie Happy Days about?', 'It is about the friendship between Tom and his dog Max.', 'the friendship between Tom and his dog Max'),
 ('7', "What is Anna's job?", 'She is a location manager. (She finds perfect places for shooting.)', "I'm a location manager"),
 ('7', 'What is Peter going to use to capture their happy moments?', 'He is going to use drones.', "I'm going to use drones."),
 ('7', 'Why does Jennifer use hand signals?', 'To calm Max.', 'I use hand signals to calm him.'),
 ('7', 'How did Chris make the sound of waves?', 'With rice and a plastic container.', 'I made that sound with rice and a plastic container.'),
]
for c in C: assert c[3] in TEXT, c[3]
# ---- 카드 ----
def acard(i, a):
    rows = ''
    for sp, en, ko in a['lines']:
        if sp == a['me']: rows += '<div class="me"><b>%s(나)</b> %s</div>' % (E(sp), E(ko))
        else: rows += '<div class="tc"><b>%s</b> <span class="en">%s</span></div>' % (E(sp), E(en))
    return '<div class="card ca"><div class="hd"><span class="no">A%d</span><span>대화 역할극</span><span class="lv">%s</span></div><div class="ti">%s</div><div class="role">나는 <b>%s</b> 역할 — 우리말 줄을 영어로 말해요</div>%s</div>' % (i, a['key'][:2], E(a['t']), E(a['me']), rows)
def bcard(i, b): return '<div class="card cb"><div class="hd"><span class="no">B%d</span><span>★ 문장 말하기</span><span class="lv">%s과</span></div><div class="q">%s</div><div class="ft">→ 영어 문장으로 말해요</div></div>' % (i, b[0], E(b[1]))
def ccard(i, c): return '<div class="card cc"><div class="hd"><span class="no">C%d</span><span>본문 질문</span><span class="lv">%s과</span></div><div class="q en">%s</div><div class="ft">→ 영어로 대답해요 (한 문장 또는 짧게)</div></div>' % (i, c[0], E(c[1]))
def pages(cards, per, cls):
    return ''.join('<div class="page"><div class="grid %s">%s</div><div class="cut">✂ 점선을 따라 잘라서 뽑기 통에 넣어요</div></div>' % (cls, ''.join(cards[k:k + per])) for k in range(0, len(cards), per))
cards = pages([acard(i, a) for i, a in enumerate(A, 1)], 6, 'g6') + pages([bcard(i, b) for i, b in enumerate(B, 1)], 15, 'g15') + pages([ccard(i, c) for i, c in enumerate(C, 1)], 15, 'g15')
# ---- 선생님 정답지 ----
ta = ''.join('<tr><td class="n">A%d</td><td>%s<br><small>학생 = %s</small></td><td class="en">%s</td></tr>' % (i, E(a['t']), E(a['me']), '<br>'.join(E(en) for sp, en, ko in a['lines'] if sp == a['me'])) for i, a in enumerate(A, 1))
tb = ''.join('<tr><td class="n">B%d</td><td>%s</td><td class="en">%s</td></tr>' % (i, E(b[1]), E(b[2])) for i, b in enumerate(B, 1))
tc = ''.join('<tr><td class="n">C%d</td><td class="en">%s</td><td class="en">%s</td></tr>' % (i, E(c[1]), E(c[2])) for i, c in enumerate(C, 1))
teacher = ('<div class="page t"><h1>오럴 테스트 정답지 (선생님용) · 중산중1 5·6·7과</h1>'
  '<p class="how"><b>진행 (한 명 2~3분)</b> A 1장(대화 역할극: 선생님이 영어 줄을 읽고, 학생은 우리말 줄을 영어로) → B 3장(★ 문장) → C 1장(본문 질문). 뽑은 카드는 다시 통에 넣어요. '
  '<b>채점</b> ○ 정확 / △ 작은 실수(관사·발음 정도) / ✕ 못 함 · <b>꼭 정확히</b>: must not ↔ don\'t have to, 시제(was·saw·threw), want to be, interested in, to부정사</p>'
  '<h2>A 대화 역할극 — 학생이 말해야 할 영어</h2><table>' + ta + '</table></div>'
  '<div class="page t"><h2>B ★ 문장 (우리말 → 영어)</h2><table>' + tb + '</table></div><div class="page t"><h2>C 본문 질문 (모범 답 · 같은 뜻이면 ○)</h2><table>' + tc + '</table></div>')
rows = ''.join('<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>' for _ in range(16))
score = ('<div class="page t"><h1>오럴 테스트 채점표 · 중산중1 5·6·7과 · 날짜 ________</h1>'
  '<p class="how">카드 번호를 적고 ○△✕ 표시 · 통과 기준(예): A ○ 또는 △ + B 3개 중 2개 ○ + C ○/△ → 못 넘으면 다음 날 재시험</p>'
  '<table class="sc"><tr><th>이름</th><th>A (번호 · ○△✕)</th><th>B ①</th><th>B ②</th><th>B ③</th><th>C</th><th>통과</th><th>재시험 날짜</th><th>메모</th></tr>' + rows + '</table></div>')
CSS = '''<style>
@page { size: A4 portrait; margin: 8mm }
* { box-sizing: border-box; margin: 0; padding: 0 }
body { font-family: 'Noto Sans KR', sans-serif; color: #111 }
.page { width: 194mm; height: 281mm; page-break-after: always; overflow: hidden; display: flex; flex-direction: column }
.page:last-child { page-break-after: auto }
.grid { flex: 1; display: grid; gap: 0; border-top: 1px dashed #999; border-left: 1px dashed #999 }
.g6 { grid-template-columns: 1fr 1fr; grid-template-rows: repeat(3, 1fr) } .g15 { grid-template-columns: repeat(3, 1fr); grid-template-rows: repeat(5, 1fr) }
.card { border-right: 1px dashed #999; border-bottom: 1px dashed #999; padding: 3mm 3.4mm; display: flex; flex-direction: column; gap: 1.2mm; overflow: hidden }
.hd { display: flex; align-items: center; gap: 2mm; font-size: 8.5pt; font-weight: 700; color: #555 } .hd .no { color: #fff; border-radius: 1mm; padding: 0.3mm 2mm; font-size: 12pt; font-weight: 800 } .hd .lv { margin-left: auto; font-size: 9pt; color: #111 }
.ca .no { background: #2563eb } .cb .no { background: #be123c } .cc .no { background: #0f766e }
.ti { font-weight: 800; font-size: 10.5pt } .role { font-size: 8.4pt; background: #eff6ff; border-radius: 1mm; padding: 0.6mm 1.6mm }
.me { font-size: 9.6pt; line-height: 1.35; font-weight: 700; border-left: 2.4px solid #2563eb; padding-left: 1.6mm } .me b { color: #2563eb; font-size: 8pt; margin-right: 1mm }
.tc { font-size: 8.6pt; line-height: 1.3; color: #555; padding-left: 2mm } .tc b { font-size: 7.6pt; margin-right: 1mm }
.en { font-family: 'Noto Serif', serif }
.q { flex: 1; display: flex; align-items: center; font-size: 11pt; font-weight: 700; line-height: 1.45 } .cc .q { font-size: 11.6pt }
.ft { font-size: 7.8pt; color: #777 }
.cut { font-size: 7.5pt; color: #999; text-align: center; margin-top: 1mm }
.t h1 { font-size: 13pt; border-bottom: 2px solid #111; padding-bottom: 1mm; margin-bottom: 2mm } .t h2 { font-size: 10.5pt; margin: 2.4mm 0 1mm; color: #1d4ed8 }
.how { font-size: 8.4pt; background: #fff7ed; border: 0.8px solid #f59e0b; border-radius: 1mm; padding: 1mm 2mm; line-height: 1.5 }
.t table { border-collapse: collapse; width: 100%; font-size: 8.4pt } .t td, .t th { border: 0.6px solid #aaa; padding: 0.6mm 1.4mm; vertical-align: top; line-height: 1.35 } .t td.n { width: 9mm; font-weight: 800; text-align: center }
.t td.en { font-size: 9pt } .t small { color: #777 }
.sc th { background: #f1f5f9; font-size: 8.4pt } .sc td { height: 13.5mm }
</style>'''
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;700;800&family=Noto+Serif:wght@400;700&display=swap" rel="stylesheet">'
doc = '<!doctype html><html><head><meta charset="utf-8">' + FONTS + CSS + '</head><body>' + teacher + score + cards + '</body></html>'
open(OUT + 'oral.html', 'w', encoding='utf-8').write(doc)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 794, 'height': 1123})
    pg.goto('file://' + OUT + 'oral.html'); pg.wait_for_timeout(1500)
    print('card overflow', pg.evaluate("[...document.querySelectorAll('.card')].map((c,i)=>c.scrollHeight>c.clientHeight+1?c.querySelector('.no').textContent:null).filter(Boolean)"),
          'teacher overflow', pg.evaluate("[...document.querySelectorAll('.page.t')].map(c=>c.scrollHeight>c.clientHeight+1)"))
    pg.pdf(path=OUT + '중산중1_5-7과_오럴테스트_뽑기세트.pdf', prefer_css_page_size=True, print_background=True); b.close()
