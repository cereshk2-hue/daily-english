# 12/17 대진고2 시험 직전 '꼭 보고 들어갈' 프린트 — 중산고1 12/6판(js1last) 형식, 아이의 최종 예상 1회 실제 오답으로 원칙 정리
# 1쪽: 선택형 실수 방지 3원칙(실제 오답) + 3초 질문 / 2쪽: 서술형 감점 방지 체크 + 시간 배분 / 3쪽~: 범위 32지문 함정 vs 진짜 + 시험 말 + ★ 어법·서술형
import sys, html, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rows import R
OUT = '/home/claude/out/djlast'; os.makedirs(OUT, exist_ok=True)
E = lambda s: html.escape(s, quote=False)
CSS = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'css.txt'), encoding='utf-8').read()
CSS = CSS.replace('</style>', '''@page { margin: 9mm 10mm 10mm !important } body { font-size: 10.8pt !important; line-height: 1.42 } .rule { padding: 2mm 2.6mm !important } .ex td, .ex th { padding: 1mm 1.6mm !important } .q3 { padding: 2mm 3.5mm !important } .q3 li { margin: .5mm 0 !important } .tm td, .tm th { padding: 1.5mm 2.2mm !important } .rules2 { margin: 2.5mm 0 !important } h1 { font-size: 18pt !important } h2 { font-size: 13pt !important } .sub { font-size: 10pt !important }
.ex td { font-size: 10.2pt !important } .q3 li { font-size: 11pt !important } .rules2 div, .tip { font-size: 10.8pt !important } .tm td, .tm th { font-size: 10.8pt !important }
.ps td { font-size: 10pt !important; line-height: 1.38 !important; padding: 1.4mm 1.8mm !important } .ps th { font-size: 9.6pt } .no i { font-size: 9pt !important }
.k { font-size: 8.8pt !important; line-height: 1.3 !important } .ex .k, .rules2 .k { font-size: 9pt !important } .rule { margin-bottom: 2.4mm }
.ps td.st { font-size: 9.4pt !important; color: #1e3a8a; font-family: 'Noto Sans CJK KR', sans-serif } .ps td.st b { color: #b91c1c }
.chk td, .chk th { font-size: 10.8pt; padding: 1.3mm 2mm } .chk td:first-child { width: 20%; font-weight: 700 } .chk td:nth-child(3) { font-family: 'Noto Serif', serif }
.chk .bad { color: #b91c1c } .chk .good { color: #15803d; font-weight: 700 }
</style>''')
P1 = '''
<h1>대진고2 시험 직전 <b>꼭 보고 들어갈</b> 프린트</h1>
<div class="sub">능률(오선영) 3·4과 + 10월 고2 학평 20~24·29~42 · 선택형 20 + 논술형 5 · <b>최종 예상 1회에서 실제로 틀린 방식</b>으로 정리</div>
<div class="rule"><div class="rn">원칙 ①</div><div><h2>밑줄 단어·요약 빈칸은 '반대말'로 바꿔 넣어 보기!</h2>
<p>대진고는 학교 어휘 프린트의 <b>반의어</b>를 끼워 넣어요. 밑줄 단어를 <b>반대말로 바꿨을 때 더 자연스러우면</b> 그게 틀린 거예요.</p>
<table class="ex"><tr><th>1회</th><th>내가 놓친 것 ✘</th><th>정답 ✔</th></tr>
<tr><td>6번 어휘</td><td><i>gaze</i><span class="k">(응시하다)</span>를 그냥 지나침</td><td>제목이 <i>at a Glance</i><span class="k">(한눈에)</span> → gaze ↔ <b>glance</b></td></tr>
<tr><td>3번 요약</td><td>(A)·(B) 중 한쪽만 맞는 선지</td><td>쉽고 단순 → <b>effortless</b> · 과반 없이 이김 → <b>crown</b><span class="k">(우승시키다)</span> — <b>둘 다</b> 맞아야</td></tr>
<tr><td>단골 짝</td><td colspan="2">extend ↔ <b>curtail</b> · invaluable ↔ <b>worthless</b> · harmless ↔ <b>lethal</b> · follow ↔ <b>abandon</b> · diverse ↔ <b>uniform</b> · flawless ↔ <b>flawed</b></td></tr></table></div></div>
<div class="rule"><div class="rn">원칙 ②</div><div><h2>어법은 동사부터: '하는 거야, 당하는 거야?' + 시간절엔 will ✘</h2>
<p>밑줄이 동사·분사면 <b>뒤에 목적어가 있는지</b> 먼저 봐요. 있으면 능동, 없고 by ~가 있으면 수동. when · once · until · if 절 안의 <b>will은 무조건 의심</b>.</p>
<table class="ex"><tr><th>1회</th><th>함정 ✘</th><th>정답 ✔</th></tr>
<tr><td>4번 어법</td><td>the votes it <b>was received</b></td><td>표를 '받은'(능동) → it <b>received</b> (관계사 생략돼도 능동)</td></tr>
<tr><td>16번 어법</td><td>once it <b>will be</b> in the hands of users</td><td>once 시간 부사절 → 현재 <b>is</b></td></tr>
<tr><td>논술 2 (D)</td><td><b>Rarely we can</b> ~ 을 못 찾음</td><td>부정어가 맨 앞 → <b>Rarely can we</b> enjoy ~ (Never · Little · Not until · Only도 같음)</td></tr></table></div></div>
<div class="rule"><div class="rn">원칙 ③</div><div><h2>빈칸 정답은 본문을 '바꿔 말한' 선지!</h2>
<p>빈칸 앞뒤 문장에서 근거를 찾고, <b>본문 단어 그대로가 아니라 같은 뜻을 다른 말로</b> 쓴 선지를 골라요. 반대 관점·언급 없는 해결책은 지워요.</p>
<table class="ex"><tr><th>1회</th><th>본문</th><th>정답(바꿔 말하기)</th></tr>
<tr><td>5번 빈칸</td><td>making products <i>easier to repair</i></td><td><b>rendering products simpler to fix</b> (make → render · easier → simpler · repair → fix)</td></tr>
<tr><td>11번 빈칸</td><td>every great thinker <i>is of her own time</i></td><td><b>even the greatest minds are products of their era</b></td></tr></table></div></div>
<div class="q3"><h2>답 고르기 직전 3초 질문</h2><ol>
<li>밑줄 단어를 <b>반대말</b>로 바꿔 봤나? (어휘·요약)</li>
<li>동사 뒤에 <b>목적어</b>가 있나? 시간·조건절에 <b>will</b>이 있나? (어법)</li>
<li>이 선지의 근거 문장을 <b>손가락으로 짚을 수 있나</b>? 못 짚으면 버림 (빈칸·일치)</li></ol></div>
'''
P2 = '''
<h1 class="pb">서술형 <b>감점 방지</b> 체크 — 1회에서 실제로 깎인 곳</h1>
<div class="sub">답을 다 쓴 뒤 <b>아래 8줄만</b> 손가락으로 짚으며 확인. 대진고 서술형은 '변형 개수·추가 단어 개수'까지 맞아야 점수예요.</div>
<table class="chk"><tr><th>체크</th><th>1회에서 쓴 것 ✘</th><th>이렇게 ✔</th></tr>
<tr><td>① 복수 -s</td><td class="bad">costly repair (s 빠짐)</td><td class="good">costly repairs · better decisions · the other options</td></tr>
<tr><td>② 전치사 짝</td><td class="bad">paying ~ costly repair (for 빠짐)</td><td class="good">pay <u>for</u> · prefer A <u>to</u> B · regard A <u>as</u> B · be limited <u>to</u> -ing</td></tr>
<tr><td>③ 수동태</td><td class="bad">be동사 빠뜨리고 designed만</td><td class="good">are designed · can be repaired · have been developed (be + p.p.)</td></tr>
<tr><td>④ 비교급</td><td class="bad">[보기]의 good을 그대로</td><td class="good">good → better · fair → fairer · little → less (far + 비교급)</td></tr>
<tr><td>⑤ 품사 바꾸기</td><td class="bad">(C) specialization</td><td class="good">divide → <b>division</b> · easy → easily · curiosity → curious · weaken → weakening</td></tr>
<tr><td>⑥ 도치</td><td class="bad">Rarely we can을 못 찾음</td><td class="good">Rarely can we · Never before have ~ · Were that the case(If 생략)</td></tr>
<tr><td>⑦ 시간·조건절</td><td class="bad">(1회 16번) once ~ will be</td><td class="good">if all these goals <b>are achieved</b> (when · once · until · before도)</td></tr>
<tr><td>⑧ 개수 세기</td><td colspan="2">[보기] 단어를 <b>다 썼나</b>? '변형 ○개 · 추가 ○개' 조건을 <b>손가락으로 세었나</b>? 철자 · 대소문자 · 마침표</td></tr></table>
<h1 style="margin-top:4mm;font-size:13pt">시간 배분 — <b>서술형 15분을 지켜라</b></h1>
<table class="tm"><tr><th>시계</th><th>할 일</th><th>체크</th></tr>
<tr><td>시작 ~ 2분</td><td>이름·번호 → 전체 훑기 (논술형 위치 · 묶음 지문 확인)</td><td>□</td></tr>
<tr><td>~ 28분</td><td>선택형 1~20번 (한 문제 2분 넘으면 ☆ 표시하고 넘어가기)</td><td>□</td></tr>
<tr><td>~ 43분</td><td><b>논술형 5문항</b> — 답부터 쓰고, 위 체크 ①~⑧</td><td>□</td></tr>
<tr><td>~ 47분</td><td>☆ 문제 다시 보기</td><td>□</td></tr>
<tr><td><b>47분</b></td><td><b>무조건 OMR 마킹</b> + 서술형 답안 옮겨 적은 것 확인</td><td>□</td></tr></table>
<div class="rules2">
<div><b>순서·삽입 단서</b><br><i>this · such · these · it · However · Either way · Another</i> → 가리키는 말이 <b>바로 앞</b>에 있어야 해요. 순서·삽입 1·2회에서 연습한 그대로!</div>
<div><b>묶음 지문 [1~3]</b><br>지문을 한 번 읽고 <b>세 문제를 한꺼번에</b>. 네모 어휘는 반대말 짝부터 확인.</div></div>
<div class="tip">모르는 단어 하나에 멈추지 말기. <b>방향(+/−)과 반대말 짝</b>으로 대부분 풀려요. 마지막 3분은 <b>마킹 + 서술형 철자</b> 시간!</div>
'''
rows = []
for no, ty, trap, real, o, ok, e, ek, x, xk, st in R:
    cell = '<div class="o">%s</div><div class="k">%s</div><div class="e">→ %s</div><div class="k">%s</div><div class="x">⇒ %s</div><div class="k">%s</div>' % (E(o), ok, E(e), ek, E(x), xk)
    rows.append('<tr><td class="no">%s<br><i>%s</i></td><td class="tr">✘ %s</td><td class="re">✔ %s</td><td class="pp">%s</td><td class="st">%s</td></tr>' % (no, ty, trap, real, cell, st))
P3 = ('<h1 class="pb">범위 32지문 — <b>함정 ✘ vs 진짜 ✔</b> + 시험 말 + ★ 어법·서술형</h1>'
      '<div class="sub">시험장 가기 전 마지막으로 훑기. <span class="o">회색 = 본문</span> → <span class="e">쉬운 말</span> ⇒ <span class="x">시험 말(선지에 나오는 바꿔 말하기)</span> · 오른쪽 ★ = 대진고가 좋아하는 어법·서술형 포인트</div>'
      '<table class="ps"><tr><th style="width:9%">지문</th><th style="width:14%">함정(이렇게 읽으면 ✘)</th><th style="width:17%">진짜</th><th style="width:34%">본문 → 쉬운 말 ⇒ 시험 말</th><th>★ 어법·서술형</th></tr>' + ''.join(rows) + '</table>')
doc = '<!DOCTYPE html><html><head><meta charset="utf-8">' + CSS + '</head><body>' + P1 + P2 + P3 + '</body></html>'
hp = OUT + '/last_dj2.html'; open(hp, 'w').write(doc)
from playwright.sync_api import sync_playwright
PDF = OUT + '/대진고2_시험직전_꼭보고갈_프린트_능률34과_10월모고.pdf'
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(); pg.goto('file://' + hp); pg.wait_for_timeout(900)
    pg.pdf(path=PDF, format='A4', prefer_css_page_size=True, print_background=True); b.close()
import pypdf; print('pages', len(pypdf.PdfReader(PDF).pages))
