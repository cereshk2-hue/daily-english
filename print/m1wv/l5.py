# 12/3 중1 시험 세계관 샘플 — 중산중1 동아(윤정미) 5과 Who Threw a Cake at the Monalisa? 본문 + 대화문 한 장 (A4 가로 앞뒤)
# 앞: 대화문 세계관(대화 1~5 흐름·핵심 표현·시험 포인트 + 한눈에 표) / 뒤: 본문 세계관(사건→목격자 4명 단서→범인 추리 + 문법 걸린 핵심 문장)
# 영어 문장은 전부 m1-donga-yoon-L6 데이터(c5a·c5b·L5a·L5b)와 대조(assert)
import json, subprocess, re, html, os
P = json.loads(subprocess.check_output(['node', '-e', "global.window={};require('/home/claude/proj/data/m1-donga-yoon-L6.js');process.stdout.write(JSON.stringify(window.PKG))"]))
TXT = ' '.join(r[1] for d in P['days'] if d['id'] in ('c5a', 'c5b', 'L5a', 'L5b') for r in d['passage']).replace('’', "'")
def chk(s):
    t = re.sub(r'<[^>]+>', '', s).replace('&#x27;', "'")
    assert t in TXT, t
    return s
def K(s): return '<div class="key">' + chk(s) + '</div>'           # 핵심 문장 (문법 부분은 <b>)
def flow(*xs): return '<div class="flow">' + '<span class="ar">→</span>'.join('<span class="nd">%s</span>' % x for x in xs) + '</div>'
def row(lb, cls, s): return '<div class="row"><span class="lb %s">%s</span><div>%s</div></div>' % (cls, lb, s)
def cell(no, color, ty, ti, body): return '<div class="cell"><div class="h"><span class="no" style="background:%s">%s</span><span class="ty" style="color:%s">%s</span><span class="ti">%s</span></div>%s</div>' % (color, no, color, ty, ti, body)
B, G, R, T, V = '#2563eb', '#b45309', '#be123c', '#0f766e', '#7c3aed'
F = []   # 앞면: 대화문
F.append(cell('대화 1', B, '금지 · 불필요', '통화하면 안 돼요 → 끌 필요는 없어요', flow('여자: 통화 금지 알림', '소년: 사과 + 폰 끌게요', '여자: 끌 필요 없음, 문자는 OK', '소년: 감사') +
  K("Excuse me, but you <b>must not</b> talk on the phone here.") + K("You <b>don't have to</b>. Texting is OK.") +
  row('포인트', 's', '<b>must not</b> = ~하면 안 된다(금지) ≠ <b>don\'t have to</b> = ~할 필요 없다(불필요)<br>You don\'t have to (turn off your phone). → 뒤가 생략된 것') +
  row('표현', 'v', 'I\'m terribly sorry. 정말 죄송합니다 · turn off 끄다 · Texting(문자하는 것)이 주어 → is')))
F.append(cell('대화 2', B, '허가 · 거절', '황금 곰을 만져도 되나요?', flow('소녀: 만져도 되나요?', '남자: 안 돼요 + 이 방의 어떤 것도 만지면 안 됨', '소녀: 알겠어요') +
  K("Excuse me. <b>May I</b> touch this golden bear?") + K("<b>No, you may not.</b> You <b>must not</b> touch anything in this room.") +
  row('포인트', 's', 'May I ~? 에 대한 대답 → <b>Yes, you may.</b> / <b>No, you may not.</b> (may로 받기)<br>must not + 동사원형(touch) · anything 어떤 것도')))
F.append(cell('대화 3', B, '허락 + 금지', '비디오방에 가도 돼요? → 뛰지는 마', flow('아들: 가도 돼요?', '엄마: 물론, 하지만 뛰지 마', '아들: 왜요?', '엄마: 표지판 → 박물관 안에서 뛰면 안 됨') +
  K("<b>May I</b> go to the video room, Mom?") + K("Of course, <b>but don't run</b>.") + K("Look at that sign. You <b>must not</b> run inside the museum.") +
  row('포인트', 's', '허락(Of course) <b>+ but</b> 금지 · <b>Why not?</b> = 왜 안 돼요?(이유 묻기)<br>don\'t run = You must not run (금지 명령)')))
F.append(cell('대화 4', B, '거절 · 다른 것 묻기', '음식을 가지고 들어가도 되나요?', flow('소년: 음식 가져가도 돼요?', '여자: 안 돼요, 음식 반입 금지', '소년: 물은요?', '여자: 병에 든 물만 OK') +
  K("<b>May I</b> take food into the museum?") + K("No, you may not. You <b>must not</b> bring any food inside.") + K("<b>How about</b> water?") + K("<b>Only</b> bottled water is OK.") +
  row('포인트', 's', '<b>How about ~?</b> = ~은 어때요?(다른 것 묻기) · <b>Only</b> 병에 든 물만 → 그냥 물(X)')))
F.append(cell('대화 5', B, '미술관 · 순서 배열 단골', '해바라기 사진은 OK, 플래시는 NO', flow('안내: 반 고흐의 해바라기', '소녀: 사진 찍어도 되나요?', '안내: 되지만 플래시는 금지', '소녀: 왜요? 어두운데', '안내: 플래시가 그림 훼손', '소녀: 몰랐어요', '다음은 모네') +
  K("<b>May I</b> take a picture of it?") + K("Yes, you may, <b>but</b> you <b>must not</b> use the flash.") + K("I'm sorry, but <b>using the flash</b> can damage paintings.") +
  row('포인트', 's', 'Why not?의 <b>이유</b> = 플래시가 그림을 훼손 · <b>using the flash</b>(동명사 주어) + can<br>작가 순서: 반 고흐(Sunflowers) → 다음 모네(Monet)')))
TB = ('<table class="tb"><tr><th>허가 묻기</th><td><b>May I</b> ~? = <b>Can I</b> ~?</td></tr>'
      '<tr><th>허락하기</th><td>Yes, you may. / Of course. / Sure.</td></tr>'
      '<tr><th>거절하기</th><td>No, you may not. / I\'m sorry, but you can\'t.</td></tr>'
      '<tr><th>금지하기</th><td>You <b>must not</b> + 동사원형 = <b>Don\'t</b> + 동사원형</td></tr>'
      '<tr><th>불필요</th><td>You <b>don\'t have to</b> + 동사원형 (~할 필요 없다)</td></tr></table>')
F.append(cell('한눈에', R, '대화문 핵심 표현', '허가 · 허락 · 거절 · 금지', TB +
  row('함정', 's', '<b>must not</b>(금지) ↔ <b>don\'t have to</b>(불필요) 뜻 구별 문제 1순위<br>May I ~? → 대답도 may로: No, you <b>may</b> not.<br>must not 뒤 동사원형: must not <s>runs / to run</s> → run') +
  row('흐름', 'v', '대화 1~4 = 장소마다 금지(통화·만지기·뛰기·음식) · 대화 5 = 미술관 플래시 금지')))
Bk = []  # 뒷면: 본문
Bk.append(cell('❶', T, '사건 발생', '모나리자에 케이크가 날아왔다!', flow('지난 토요일', '보테로 박물관(콜롬비아 보고타)', '누군가 모나리자에 케이크', '목격자 4명', '범인을 찾아라') +
  K("Last Saturday, someone <b>threw</b> a cake at the Monalisa in the Botero Museum in Bogota, Colombia.") + K("<b>There were</b> four eyewitnesses.") +
  row('문법', 'g', '<b>There were</b> + 복수 명사(four eyewitnesses) · throw – <b>threw</b> – thrown') +
  row('표현', 'v', 'throw A at B: A를 B에게 던지다 · eyewitness 목격자 · criminal 범인')))
Bk.append(cell('❷-1', T, '목격자 ① Ann Jones (방문객)', '단서: 휠체어 앞 노인, 나(170cm)보다 조금 더 큼', flow('모나리자를 보는 중', '케이크 날아옴', '돌아보니 노인', '휠체어 앞에 서 있음', '나보다 조금 큼') +
  K("I <b>was looking</b> at the Monalisa, and someone threw a cake at the painting.") + K("He <b>was standing</b> in front of a wheelchair.") + K("I'm about 170 cm tall, and he was <b>a little taller than</b> me.") +
  row('문법', 'g', '과거진행형 <b>was + -ing</b> · <b>a little + 비교급 + than</b> (조금 더 ~한)') + row('단서', 's', '키 = 170cm보다 <b>조금</b> 큼')))
Bk.append(cell('❷-2', T, '목격자 ② Carlos Diaz (청소부)', '단서: 가발! 사실은 긴 갈색 머리 젊은 남자', flow('회색 머리 노인 도망', '머리에서 무언가 떨어짐', '= 가발', '쫓았지만 못 잡음', '나보다 빠름', '사실 젊은 남자') +
  K("An old man <b>with</b> gray hair <b>was running</b> away, and something fell off his head.") + K("He was <b>faster than</b> me.") + K("He was a young man <b>with</b> long brown hair.") +
  row('문법', 'g', '<b>with</b> + 머리(특징) = ~을 가진 · 비교급 <b>faster than</b> · was running away') + row('단서', 's', '머리 = <b>길고 갈색</b> (회색은 가발)')))
Bk.append(cell('❸-1', T, '목격자 ③ Diego Perez (경비원)', '단서: 휠체어 옆 케이크 상자 → Camila 빵집', flow('범죄 현장', '그림 곳곳에 케이크 조각', '그림 근처 휠체어', '그 옆 케이크 상자', 'Camila 빵집 상자') +
  K("I went to the crime scene, and <b>there were</b> pieces of cake all over the painting.") + K("<b>There was</b> also a wheelchair near the painting, and I found a cake box next to the wheelchair.") +
  row('문법', 'g', '<b>There were</b> + 복수(pieces of cake) / <b>There was</b> + 단수(a wheelchair)') + row('표현', 'v', 'crime scene 범죄 현장 · all over ~ 곳곳에 · next to ~ 옆에')))
Bk.append(cell('❸-2', T, '목격자 ④ Camila Santos (빵집 주인)', '단서: 영어만, 가장 작은 케이크, 파란 눈', flow('지난 금요일 젊은 남자', '스페인어 못 알아들음', '영어만 함', '가장 작은 케이크', '그날 한 개만 팔아 기억', '파란 눈') +
  K("He spoke <b>only</b> English.") + K("We had a lot of different cakes, but he just wanted <b>the smallest one</b>.") + K("We sold only one cake that day, <b>so</b> I remember him clearly.") +
  row('문법', 'g', '최상급 <b>the + -est</b> (the smallest one, one = cake) · <b>so</b> 그래서(결과)') + row('단서', 's', '언어 = <b>영어만</b> · 눈 = <b>파란색</b>')))
TS = ('<table class="tb sus"><tr><th></th><th>키</th><th>머리</th><th>언어</th><th>눈</th></tr>'
      '<tr><td>Andres Lozano</td><td>176</td><td class="x">긴 검은색</td><td class="x">스페인어·영어</td><td class="x">갈색</td></tr>'
      '<tr class="hit"><td>Larry Johnson ✔</td><td>173</td><td>긴 갈색</td><td>영어</td><td>파란색</td></tr>'
      '<tr><td>Tim Baker</td><td class="x">182</td><td>긴 갈색</td><td>영어</td><td class="x">초록색</td></tr>'
      '<tr><td>Luca Ferez</td><td class="x">166</td><td class="x">짧은 회색</td><td class="x">스페인어</td><td>파란색</td></tr></table>')
Bk.append(cell('❹', R, '범인 추리', '범인은 Larry Johnson!', TS +
  row('추리', 's', 'Ann: 170cm보다 <b>조금</b> 큼 → 173 (182는 너무 큼) · Carlos: <b>긴 갈색</b> 머리 · Camila: <b>영어만</b>, <b>파란 눈</b> → 네 단서 모두 맞는 사람 = Larry') +
  row('문법 정리', 'g', '<b>비교급</b> taller / faster than · <b>최상급</b> the smallest · <b>There is/are</b> · <b>과거진행</b> was looking · <b>with</b> + 특징') +
  row('표현', 'v', 'suspect 용의자 · Who threw the cake at the Monalisa? (과거 의문문, 누가 = Who 주어)')))
CSS = '''<style>
@page { size: A4 landscape; margin: 7mm }
* { box-sizing: border-box; margin: 0; padding: 0 }
body { font-family: 'Noto Sans KR', sans-serif; color: #111 }
.page { width: 283mm; height: 196mm; display: flex; flex-direction: column; page-break-after: always; overflow: hidden }
.page:last-child { page-break-after: auto }
.top { display: flex; justify-content: space-between; align-items: baseline; border-bottom: 1.8px solid #111; padding-bottom: 1mm; margin-bottom: 1.6mm }
.top b { font-size: 12pt } .top span { font-size: 7.6pt; color: #444 }
.guide { font-size: 7.6pt; background: #fff7ed; border: 0.8px solid #f59e0b; border-radius: 1mm; padding: 0.7mm 2mm; margin-bottom: 1.6mm }
.grid { flex: 1; min-height: 0; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); grid-template-rows: repeat(2, minmax(0, 1fr)); gap: 2mm }
.cell { font-size: 10pt; line-height: 1.38; border: 1.1px solid #333; border-radius: 1.4mm; padding: 1.6mm 2mm; overflow: hidden; display: flex; flex-direction: column; gap: 1mm }
.h { display: flex; align-items: center; gap: 1.4mm; flex-wrap: wrap; border-bottom: 0.6px dashed #999; padding-bottom: 0.8mm }
.no { color: #fff; font-weight: 800; padding: 0.2mm 1.4mm; border-radius: 0.8mm; white-space: nowrap }
.ty { font-weight: 700; font-size: 0.92em; white-space: nowrap } .ti { font-weight: 800; font-size: 1.08em; letter-spacing: -0.2px; width: 100% }
.flow { display: flex; flex-wrap: wrap; align-items: center; gap: 0.5mm 0.6mm; font-size: 0.9em }
.nd { border: 0.7px solid #888; border-radius: 0.8mm; padding: 0 1mm; background: #f8fafc } .ar { color: #888; font-weight: 700 }
.key { font-family: 'Noto Serif', serif; font-size: 1.04em; border-left: 2px solid #111; padding-left: 1.4mm; line-height: 1.3 } .key b { background: #fde68a; font-weight: 700 }
.row { display: flex; gap: 1mm; font-size: 0.95em } .lb { flex: none; font-weight: 800; font-size: 0.85em; color: #fff; border-radius: 0.6mm; padding: 0 0.8mm; height: 3.6mm; line-height: 3.6mm; margin-top: 0.3mm }
.lb.s { background: #be123c } .lb.g { background: #b45309 } .lb.v { background: #0f766e }
.tb { border-collapse: collapse; width: 100%; font-size: 0.95em } .tb th, .tb td { border: 0.6px solid #999; padding: 0.4mm 1mm; text-align: left } .tb th { background: #f1f5f9; white-space: nowrap }
.sus td, .sus th { text-align: center } .sus td:first-child { text-align: left; white-space: nowrap } .sus .x { color: #999; text-decoration: line-through } .sus .hit td { background: #fde68a; font-weight: 700 }
</style>'''
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;700;800&family=Noto+Serif:wght@400;700&display=swap" rel="stylesheet">'
def page(t, sub, guide, cells): return '<div class="page"><div class="top"><b>%s</b><span>%s</span></div><div class="guide">%s</div><div class="grid">%s</div></div>' % (t, sub, guide, ''.join(cells))
SUB = '중산중1 · 동아(윤정미) 5과 Who Threw a Cake at the Monalisa? · 대화문 + 본문 한 장'
doc = ('<!doctype html><html><head><meta charset="utf-8">' + FONTS + CSS + '</head><body>' +
       page('중산중1 시험 세계관 ① 대화문 — 박물관·미술관 예절', SUB, '<b>이렇게 공부해요</b> ① 흐름(→)을 보고 대화 순서를 말해 보기 ② 노란 표현을 가리고 영어로 말하기 ③ 포인트·함정 확인 → 대화 순서 배열·빈칸·뜻 구별 문제 대비', F) +
       page('중산중1 시험 세계관 ② 본문 — 모나리자 케이크 사건', SUB, '<b>이렇게 공부해요</b> ① 사건 → 목격자 4명 → 범인 순서로 이야기 말하기 ② 목격자마다 <b>단서 1개</b> 기억 ③ 노란 문법 부분을 가리고 문장 완성 → 내용 일치·범인 추리·어법 문제 대비', Bk) + '</body></html>')
OUT = '/home/claude/out/m1wv/'; os.makedirs(OUT, exist_ok=True)
open(OUT + 'l5.html', 'w', encoding='utf-8').write(doc)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1123, 'height': 794})
    pg.goto('file://' + OUT + 'l5.html'); pg.wait_for_timeout(1500)
    over = pg.evaluate("[...document.querySelectorAll('.cell')].map((c,i)=>c.scrollHeight>c.clientHeight+1?i:-1).filter(i=>i>=0)")
    print('overflow cells', over)
    pg.pdf(path=OUT + '중산중1_시험세계관_동아5과_대화문본문_샘플.pdf', prefer_css_page_size=True, print_background=True); b.close()
print('ok')
