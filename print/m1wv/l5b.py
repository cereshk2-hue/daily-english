# 12/3 중1 시험 세계관 샘플 2안 — 중산중1 동아(윤정미) 5과: 원문 중심 (선생님: 핵심만 보고 원문을 안 읽을까 걱정)
# 앞: 대화문 1~5 원문 전체 + 줄마다 작은 해석 + 주요 표현 노란 칠 + 대화마다 '콕' 한 줄
# 뒤: 본문 ❶~❹ 원문 전체 + 문장마다 작은 해석 + 문법 칠 + 목격자마다 단서 · 범인 추리
# 영어·해석은 앱 데이터(c5a·c5b·L5a·L5b) 그대로 가져옴 → 원문 그대로 보장. 칠할 말이 그 줄에 없으면 assert
import json, subprocess, re, html, os
P = json.loads(subprocess.check_output(['node', '-e', "global.window={};require('/home/claude/proj/data/m1-donga-yoon-L6.js');process.stdout.write(JSON.stringify(window.PKG))"]))
D = {d['id']: d['passage'] for d in P['days']}
E = lambda s: html.escape(s, quote=False)
def mark(en, hl):
    h = E(en)
    for w, cls in hl:
        x = E(w); assert x in h, (w, en); h = h.replace(x, '<b class="%s">%s</b>' % (cls, x), 1)
    return h
# 대화: (passage 줄 범위 제목, 칠할 말 [(줄 앞부분, [(말, 종류)])], 콕)
HL_C = {   # 영어 줄 시작 → 칠할 말
 "Excuse me, but you must not": [("must not", 'k')], "You don't have to.": [("don't have to", 'k')], "I'm terribly sorry.": [("turn off", 'v')],
 "Excuse me. May I touch": [("May I", 'k')], "No, you may not. You must not touch": [("No, you may not.", 'k'), ("must not", 'k')],
 "May I go to the video room": [("May I", 'k')], "Of course, but don't run.": [("Of course", 'k'), ("don't run", 'k')], "Why not?": [("Why not?", 'k')],
 "Look at that sign.": [("must not", 'k')], "May I take food": [("May I", 'k')], "No, you may not. You must not bring": [("No, you may not.", 'k'), ("must not", 'k')],
 "How about water?": [("How about", 'k')], "Only bottled water": [("Only", 'v')],
 "Wow, this is my favorite": [("May I", 'k')], "Yes, you may, but": [("Yes, you may", 'k'), ("must not", 'k')], "Why not? It's": [("Why not?", 'k')],
 "I'm sorry, but using": [("using the flash", 'g')], "Everyone, we'll move on": [("move on to", 'v')],
}
KOK = {
 '5과 대화 1': "<b>must not</b> 하면 안 된다(금지) ≠ <b>don't have to</b> 할 필요 없다 → 폰은 안 꺼도 됨, 문자는 OK",
 '5과 대화 2': "<b>May I ~?</b>에는 <b>Yes, you may. / No, you may not.</b>으로 대답",
 '5과 대화 3': "허락(Of course) <b>+ but</b> 금지(don't run) · <b>Why not?</b> = 왜 안 돼요? → 이유: 표지판",
 '5과 대화 4': "<b>How about ~?</b> = ~은요? (다른 것 묻기) · 물은 <b>병에 든 물만</b> OK",
 '5과 대화 5': "사진은 OK, <b>플래시는 금지</b> → 이유: 플래시가 그림을 훼손 · 순서: 반 고흐 → 다음 모네",
}
def dlg(pid):
    out, cur = [], None
    for sp, en, ko in D[pid]:
        if sp == '#':
            if cur: out.append(cur)
            cur = {'t': en, 'rows': []}; continue
        hl = next((v for k, v in HL_C.items() if en.startswith(k)), [])
        cur['rows'].append('<div class="ln"><span class="sp">%s</span><div><div class="en">%s</div><div class="ko">%s</div></div></div>' % (sp, mark(en, hl), E(ko)))
    out.append(cur); return out
boxes = dlg('c5a') + dlg('c5b')
used = set()
F = ''
for b in boxes:
    key = b['t'].split(' · ')[0]; used.add(key)
    F += '<div class="box"><div class="bt">%s</div>%s<div class="kok"><span>콕</span><div>%s</div></div></div>' % (E(b['t']), ''.join(b['rows']), KOK[key])
assert used == set(KOK)
TB = ('<div class="box sum"><div class="bt">대화문 주요 표현 한눈에</div><table>'
      '<tr><th>허가 묻기</th><td><b>May I</b> ~? = Can I ~?</td></tr><tr><th>허락</th><td>Yes, you may. / Of course.</td></tr>'
      '<tr><th>거절</th><td>No, you may not.</td></tr><tr><th>금지</th><td>You <b>must not</b> + 동사원형 = <b>Don\'t</b> + 동사원형</td></tr>'
      '<tr><th>불필요</th><td>You <b>don\'t have to</b> ~ (~할 필요 없다)</td></tr></table>'
      '<div class="kok"><span>함정</span><div>must not(금지) ↔ don\'t have to(불필요) · must not 뒤엔 동사원형</div></div></div>')
# 본문
HL_R = {
 "Last Saturday, someone threw": [("threw", 'g')], "There were four eyewitnesses.": [("There were", 'g')],
 "I was looking at the Monalisa": [("was looking", 'g')], "He was standing": [("was standing", 'g')], "I'm about 170 cm tall": [("a little taller than", 'g'), ("170 cm", 'c')],
 "An old man with gray hair": [("with gray hair", 'g'), ("was running", 'g')], "It was his wig.": [("wig", 'c')], "He was faster than me.": [("faster than", 'g')],
 "He was a young man with long brown hair.": [("with", 'g'), ("long brown hair", 'c')],
 "I went to the crime scene, and there were": [("there were", 'g')], "There was also a wheelchair": [("There was", 'g'), ("a cake box", 'c')], "The box was from": [("Camila's Bakery", 'c')],
 "He spoke only English.": [("only English", 'c')], "We had a lot of different cakes": [("the smallest one", 'g')], "We sold only one cake": [("so I", 'g')], "Oh, he had blue eyes.": [("blue eyes", 'c')],
}
SIDE = {   # 소제목(목격자) → 단서
 'Ann Jones, a visitor': '단서 ① 키: 170cm보다 <b>조금</b> 큼',
 'Carlos Diaz, a janitor': '단서 ② 머리: <b>길고 갈색</b> (회색은 가발)',
 'Diego Perez, a guard': '단서 ③ 휠체어 옆 케이크 상자 → <b>Camila 빵집</b>',
 'Camila Santos, the owner of Camila\'s Bakery': '단서 ④ <b>영어만</b> · <b>파란 눈</b>',
}
R, nhl = '<div>', 0
for pid in ('L5a', 'L5b'):
    for sp, en, ko in D[pid]:
        if en in ('❶', '❷', '❸', '❹'): R += '</div><div class="grp"><div class="sec">%s</div>' % en; continue
        if en in SIDE: R += ('' if R.endswith('</div>') and R.rstrip().endswith('❸</div>') or R.endswith('❷</div>') else '</div><div class="grp">') + '<div class="who">%s <span class="wk">%s</span><span class="clue">%s</span></div>' % (E(en), E(ko), SIDE[en]); continue
        if '|' in en and 'Height' in en:
            c = [x.strip() for x in en.split('|')]
            R += '<tr><td>%s</td>%s</tr>' % (E(c[0]), ''.join('<td>%s</td>' % E(x.split(':', 1)[1].strip()) for x in c[1:])); continue
        hl = next((v for k, v in HL_R.items() if en.startswith(k)), []); nhl += bool(hl)
        R += '<div class="ln"><div><div class="en">%s</div><div class="ko">%s</div></div></div>' % (mark(en, hl), E(ko))
assert nhl == len(HL_R), nhl
R += '</div>'
R = re.sub(r'(<tr>.*</tr>)', r'<table class="sus"><tr><th>용의자</th><th>키</th><th>머리</th><th>언어</th><th>눈</th></tr>\1</table>', R, flags=re.S)
R += ('<div class="box sum"><div class="bt">범인 추리</div>'
      '<div class="kok"><span>범인</span><div><b>Larry Johnson</b> — 173cm(170보다 조금 큼) · 긴 갈색 머리 · 영어만 · 파란 눈. (Tim 182 너무 큼·초록 눈 / Andres 검은 머리·스페인어 / Luca 회색·스페인어)</div></div>'
      '</div>')


# 12/3 선생님: 본문 맨 아래 '꼭 외워야 하는 문장'(주요 문법) 따로
MUST = [
 ("There were four eyewitnesses.", [("There were", 'g')], "There were + 복수"),
 ("I was looking at the Monalisa, and someone threw a cake at the painting.", [("was looking", 'g'), ("threw", 'g')], "과거진행 was + -ing · throw-threw"),
 ("I'm about 170 cm tall, and he was a little taller than me.", [("a little taller than", 'g')], "a little + 비교급 + than"),
 ("An old man with gray hair was running away, and something fell off his head.", [("with gray hair", 'g'), ("was running", 'g')], "with + 특징 · 과거진행"),
 ("He was faster than me.", [("faster than", 'g')], "비교급 -er + than"),
 ("There was also a wheelchair near the painting, and I found a cake box next to the wheelchair.", [("There was", 'g')], "There was + 단수"),
 ("I spoke to him in Spanish, but he didn't understand me.", [("didn't understand", 'g')], "didn't + 동사원형"),
 ("We had a lot of different cakes, but he just wanted the smallest one.", [("the smallest one", 'g')], "최상급 the + -est"),
 ("We sold only one cake that day, so I remember him clearly.", [("so I", 'g'), ("clearly", 'g')], "so 그래서 · 동사 꾸미는 부사 clearly"),
]
ALLR = ' '.join(r[1] for pid in ('L5a', 'L5b') for r in D[pid])
KOR = {r[1]: r[2] for pid in ('L5a', 'L5b') for r in D[pid]}
mu = ''
for i, (en, hl, tag) in enumerate(MUST, 1):
    assert en in KOR, en
    mu += '<li><div class="en">%s</div><div class="ko">%s <span class="tg">%s</span></div></li>' % (mark(en, hl), E(KOR[en]), tag)
R += '<div class="box must"><div class="bt">★ 꼭 외워야 하는 문장 (주요 문법)</div><ol>' + mu + '</ol></div>'
CSS = '''<style>
@page { size: A4 portrait; margin: 8mm 9mm }
* { box-sizing: border-box; margin: 0; padding: 0 }
body { font-family: 'Noto Sans KR', sans-serif; color: #111 }
.page { width: 192mm; height: 280mm; overflow: hidden; page-break-after: always; display: flex; flex-direction: column }
.page:last-child { page-break-after: auto }
.top { display: flex; justify-content: space-between; align-items: baseline; border-bottom: 2px solid #111; padding-bottom: 1mm; margin-bottom: 1.6mm } .top b { font-size: 13pt } .top span { font-size: 7.5pt; color: #555 }
.guide { font-size: 8pt; background: #fff7ed; border: 0.8px solid #f59e0b; border-radius: 1mm; padding: 0.8mm 2mm; margin-bottom: 2mm }
.cols { column-count: 2; column-gap: 4mm; height: 252mm; column-fill: auto }
.box { break-inside: avoid; border: 1.1px solid #333; border-radius: 1.4mm; padding: 1.6mm 2mm; margin-bottom: 2.4mm }
.bt { font-weight: 800; font-size: 9.5pt; border-bottom: 0.6px dashed #999; padding-bottom: 0.6mm; margin-bottom: 1mm; color: #1d4ed8 }
.ln { display: flex; gap: 1.4mm; margin: 0.9mm 0 } .sp { flex: none; width: 4mm; font-weight: 800; font-size: 9.5pt }
.en { font-family: 'Noto Serif', serif; font-size: 11.4pt; line-height: 1.32 } .ko { font-size: 7.8pt; color: #6b7280; line-height: 1.3 }
b.k { background: #fde68a; font-weight: 700 } b.v { background: #d1fae5; font-weight: 700 } b.g { background: #fde68a; font-weight: 700 } b.c { text-decoration: underline 1.6px #dc2626; text-underline-offset: 2px; font-weight: 700 }
.kok { font-size: 8.4pt; line-height: 1.4; margin-top: 1.2mm; display: flex; gap: 1.2mm } .kok span { flex: none; background: #be123c; color: #fff; font-weight: 800; border-radius: 0.6mm; padding: 0 1mm; height: 4mm; line-height: 4mm; font-size: 7.6pt; margin-top: 0.3mm }
.sum table { border-collapse: collapse; width: 100%; font-size: 8.6pt } .sum th, .sum td { border: 0.6px solid #aaa; padding: 0.5mm 1.2mm; text-align: left } .sum th { background: #f1f5f9; white-space: nowrap }
.sec { font-weight: 800; font-size: 11pt; color: #0f766e; margin: 1.6mm 0 0.4mm; border-bottom: 1px solid #0f766e }
.who { font-weight: 800; font-size: 9.6pt; margin: 1.6mm 0 0.6mm; background: #f1f5f9; border-radius: 1mm; padding: 0.4mm 1.4mm; break-after: avoid } .who .wk { font-weight: 400; font-size: 7.4pt; color: #6b7280; margin-left: 1mm } .clue { display: block; font-weight: 700; font-size: 8.2pt; color: #be123c }
.sus { border-collapse: collapse; width: 100%; font-size: 8.4pt; margin: 1mm 0 2mm; break-inside: avoid } .sus th, .sus td { border: 0.6px solid #999; padding: 0.4mm 1mm; text-align: center } .sus th { background: #f1f5f9 } .sus td:first-child { text-align: left; white-space: nowrap }
.grp { break-inside: avoid } .p2 .en { font-size: 9.6pt } .p2 .who { margin: 1mm 0 0.4mm } .p2 .sec { margin: 1mm 0 0.2mm } .p2 .ko { font-size: 7.2pt } .p2 .ln { margin: 0.45mm 0 } .must { border: 1.8px solid #be123c; background: #fff7f7 } .must .bt { color: #be123c } .must ol { margin: 0 0 0 4.4mm } .must li { margin: 0.5mm 0 } .must .en { font-size: 9.4pt; line-height: 1.22 } .must .ko { font-size: 6.9pt; line-height: 1.25 } .box.must { column-span: all; break-inside: avoid; padding: 1.2mm 2mm; margin-top: 1mm } .must ol { columns: 2; column-gap: 5mm } .must li { break-inside: avoid } .tg { color: #b45309; font-weight: 700 } .legend { font-size: 7.6pt; color: #444; margin-bottom: 1.4mm } .legend b { padding: 0 1mm }
</style>'''
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;700;800&family=Noto+Serif:wght@400;700&display=swap" rel="stylesheet">'
SUB = '중산중1 · 동아(윤정미) 5과 Who Threw a Cake at the Monalisa?'
doc = ('<!doctype html><html><head><meta charset="utf-8">' + FONTS + CSS + '</head><body>'
  '<div class="page"><div class="top"><b>5과 대화문 — 원문으로 읽고, 표현 콕!</b><span>' + SUB + '</span></div>'
  '<div class="guide"><b>이렇게 공부해요</b> ① 대화를 소리 내어 끝까지 읽기 ② 작은 해석은 막힐 때만 보기 ③ <b class="k">노란 표현</b>을 가리고 말해 보기 ④ <b>콕</b>에서 시험 포인트 확인</div>'
  '<div class="cols">' + F + TB + '</div></div>'
  '<div class="page p2"><div class="top"><b>5과 본문 — 원문으로 읽고, 단서·문법 콕!</b><span>' + SUB + '</span></div>'
  '<div class="guide"><b>이렇게 공부해요</b> ① 본문을 처음부터 끝까지 소리 내어 읽기 ② <b class="g">노란 칠</b> = 문법, <b class="c">빨간 밑줄</b> = 범인 단서 ③ 목격자마다 단서 1개 말해 보기 ④ 마지막 표로 범인 찾기</div>'
  '<div class="cols">' + R + '</div></div></body></html>')
OUT = '/home/claude/out/m1wv/'; os.makedirs(OUT, exist_ok=True)
open(OUT + 'l5b.html', 'w', encoding='utf-8').write(doc)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 794, 'height': 1123})
    pg.goto('file://' + OUT + 'l5b.html'); pg.wait_for_timeout(1500)
    print('overflow', pg.evaluate("[...document.querySelectorAll('.cols')].map(c=>{var r=c.getBoundingClientRect();return [...c.querySelectorAll('*')].some(e=>{var q=e.getBoundingClientRect();return q.right>r.right+2||q.bottom>r.bottom+2})})"))
    pg.pdf(path=OUT + '중산중1_시험세계관_동아5과_원문판_샘플.pdf', prefer_css_page_size=True, print_background=True); b.close()
