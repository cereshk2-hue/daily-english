# 12/6 중산고1 시험 직전 '꼭 보고 들어갈' 프린트 — 1학기 중간 오답 분석(17~23 연속 오답, 바꿔 말한 정답·방향 놓침) 보완
# 1쪽: 실수 방지 3원칙(학생 실제 오답 예) + 3초 질문 / 2쪽: 시간 배분(선택형만, 서술형 없음) / 3~4쪽: 범위 24지문 함정 vs 진짜 + 바꿔 말하기
import sys, re, html
sys.path.insert(0, '/home/claude/srcrepo/print/js1cheat'); sys.path.insert(0, '/home/claude/srcrepo/gen/blank')
import data
OUT = '/home/claude/out/js1last'; import os; os.makedirs(OUT, exist_ok=True)
E = lambda s: html.escape(s, quote=False)
def key_of(src):
    s = src.replace('9월 ', '').replace('YBM ', '').replace('41~42', '41·42'); return s
import ast, data2, ag1, jd1, ent
SCH = sys.argv[1] if len(sys.argv) > 1 else 'js1'
CFG = {'js1': ('중산고1', data, ent.JS1, '9월 모고 + YBM 3과', '9월모고_YBM3과', None),
       'js2': ('중산고2', data2, ent.JS2, '9월 모고 + 미래엔 4과', '9월모고_미래엔4과', 27),
       'ag1': ('안곡고1', ag1, ent.AG1, '동아 3·4과 + 9·10월 모고', '동아34과_9·10월모고', 30),
       'jd1': ('저동고1', jd1, ent.JD1, '능률 3·4과 + 10월 모고', '능률34과_10월모고', None)}[SCH]
NAME, MOD, ENT, RANGE, FTAG, NQ = CFG
def tsum(c):
    v = c['sum'] if 'sum' in c else data.SUM[c['no']]
    if c['no'] in getattr(MOD, 'SUM', {}) and MOD is data: v = data.SUM[c['no']]
    return ast.literal_eval(v) if isinstance(v, str) else v
def label(no):
    if '과' in no: return {'js1': 'YBM ', 'js2': '미래엔 ', 'ag1': '동아 ', 'jd1': '능률 '}[SCH] + no
    if no.startswith(('9월', '10월')): return no
    return {'js1': '9월 ', 'js2': '9월 ', 'jd1': '10월 '}.get(SCH, '') + no
rows = []
for c in MOD.C:
    no = c['no']; o, ok, e, ek, x, xk = ENT[no]
    trap, real = tsum(c)
    cell = ('<div class="o">%s</div><div class="k">%s</div><div class="e">→ %s</div><div class="k">%s</div><div class="x">⇒ %s</div><div class="k">%s</div>'
            % (E(o), ok, E(e), ek, E(x), xk))
    rows.append('<tr><td class="no">%s<br><i>%s</i></td><td class="tr">✘ %s</td><td class="re">✔ %s</td><td class="pp">%s</td></tr>' % (label(no), c['ty'], trap, real, cell))
assert len(rows) == 24, len(rows)
OWN = SCH == 'js1'
P1 = '''
<h1>__NAME__ 시험 직전 <b>꼭 보고 들어갈</b> 프린트</h1>
<div class="sub">__SUB1__</div>
<div class="rule"><div class="rn">원칙 ①</div><div><h2>본문 단어가 많은 선지는 일단 의심!</h2>
<p>정답은 거의 항상 <b>본문 단어 없이 바꿔 말한</b> 선지예요. 본문 단어를 그대로 많이 가진 선지는 <b>함정</b>일 때가 많아요.</p>
<table class="ex"><tr><th>__EXH__</th><th>__PICK__</th><th>정답 ✔</th></tr>
<tr><td>17번 빈칸</td><td>본문의 <i>efficiently</i><span class="k">(효율적으로)</span>가 그대로 들어 있는 ②</td><td>본문 단어 없이 '세상을 있는 그대로 보지 않는다'고 바꿔 말한 ①</td></tr>
<tr><td>2번 일치</td><td><i>jet propulsion · patents · supernova</i><span class="k">(제트 추진 · 특허 · 초신성)</span>를 섞어 놓은 ⑤</td><td>'developed jet engines' → <i>worked on jet engines</i><span class="k">(제트 엔진을 연구했다)</span> ④</td></tr>
<tr><td>14번 빈칸</td><td>그럴듯한 <i>technical innovation</i><span class="k">(기술 혁신)</span></td><td>'환경을 해친다' → <i>ecological burden</i><span class="k">(생태적 부담)</span></td></tr></table></div></div>
<div class="rule"><div class="rn">원칙 ②</div><div><h2>선지 보기 전에 글의 방향(+ / −)부터!</h2>
<p>첫 두 줄과 <b>However · But · Instead</b> 뒤를 읽고, 필자가 <b>좋다는 건지 / 문제라는 건지</b> 한 단어로 정해요. 방향이 반대인 선지는 단어가 아무리 비슷해도 지워요.</p>
<table class="ex"><tr><th>__EXH__</th><th>__PICK__</th><th>왜 틀렸나</th></tr>
<tr><td>8번 제목</td><td>장애인을 <b>돕는</b> 디지털 기술(+)</td><td>글은 장애인의 필요가 <b>소외돼 왔다</b>(−) → 정답 'Missing Piece'<span class="k">(빠진 조각)</span></td></tr>
<tr><td>21번 요약</td><td><i>physical power</i><span class="k">(신체적 힘)</span></td><td>글은 '<b>정신적</b> 준비'가 핵심 → <i>mental discipline</i><span class="k">(정신적 단련)</span></td></tr>
<tr><td>6번 주제</td><td>언어 습득(아기 옹알이)</td><td>예시 하나일 뿐, 글 전체는 '<b>관찰 학습</b>'</td></tr></table></div></div>
<div class="rule"><div class="rn">원칙 ③</div><div><h2>일치·불일치는 '반대말 바꿔치기'를 찾아라!</h2>
<p>선지를 본문 문장과 <b>한 단어씩</b> 맞대 보세요. 특히 <b>동사</b>와 <b>few · never · only · new · replace</b> 같은 말이 뒤집혀 있어요.</p>
<table class="ex"><tr><th>__EXH__</th><th>본문</th><th>선지(바꿔치기)</th></tr>
<tr><td>23번</td><td>내 안의 생각을 <b>다시 켠다</b>(relighting one's own)</td><td><b>새</b> 생각이 <b>대신한다</b>(new … replace) → 불일치 ⑤</td></tr>
<tr><td>22번</td><td>질병을 <b>거의 앓지 않았다</b>(suffered very few)</td><td>질병에 <b>취약했다</b> → 불일치 ②</td></tr></table></div></div>
<div class="q3"><h2>답 고르기 직전 3초 질문</h2><ol>
<li>이 선지에 <b>본문 단어가 몇 개</b>? 많으면 → 한 번 더 의심</li>
<li>선지의 <b>방향(+ / −)</b>이 글과 같은가?</li>
<li>본문의 <b>어느 문장</b>이 이 말을 하는지 <b>손가락으로 짚을 수 있나</b>? 못 짚으면 → 버림</li></ol></div>
'''
P2 = '''
<h1 class="pb">시간 배분 — <b>뒤쪽 문제를 지켜라</b></h1>
<div class="sub">__SUB2__</div>
<table class="tm"><tr><th>시계</th><th>할 일</th><th>체크</th></tr>
<tr><td>시작 ~ 2분</td><td>OMR에 이름·번호 먼저 → 시험지 전체 훑기(문항 수·장문 위치 확인)</td><td>□</td></tr>
<tr><td>~ 15분</td><td>앞쪽(일치·요지·주제·제목·어법·어휘) <b>__Q40__</b>까지</td><td>□</td></tr>
<tr><td>~ 32분</td><td><b>빈칸</b>까지 끝내기 (빈칸 한 문제 최대 3분)</td><td>□</td></tr>
<tr><td>~ 42분</td><td>무관·순서·요약·장문·불일치까지 <b>끝 문제</b>까지</td><td>□</td></tr>
<tr><td>42 ~ 47분</td><td>☆ 표시한 문제 다시 보기</td><td>□</td></tr>
<tr><td><b>47분</b></td><td><b>무조건 OMR 마킹 시작</b> (안 푼 문제도 찍어서라도 칠하기)</td><td>□</td></tr></table>
<div class="rules2">
<div><b>2분 규칙</b><br>한 문제에 2분이 넘으면 <b>☆ 표시하고 넘어가요.</b> 뒤에 더 쉬운 고배점 문제가 기다려요.</div>
<div><b>빈칸·요약 먼저 읽는 곳</b><br>빈칸 문장 → 첫 두 줄 → However 뒤. 지문을 처음부터 끝까지 다 해석하지 않아도 돼요.</div>
<div><b>순서 문제 단서</b><br><i>the criticism · this · such · However</i><span class="k">(그 비판 · 이것 · 그러한 · 그러나)</span>처럼 <b>앞 내용을 가리키는 말</b>이 있는 단락은 그 '앞 내용' 뒤에 와요.</div>
<div><b>마음가짐</b><br>모르는 단어 하나에 멈추지 말기. 정답은 <b>방향</b>으로 고를 수 있어요.</div></div>
<div class="tip">문항 수가 지난번과 달라도 같은 비율로 쓰면 돼요. <b>마지막 8분은 다시 보기 + 마킹 시간</b>으로 꼭 남겨 두기!</div>
'''
P3 = '''<h1 class="pb">범위 24지문 — <b>함정 방향 ✘ vs 진짜 방향 ✔</b> + 쉬운 말 ⇒ 시험 말</h1>
<div class="sub">시험장 가기 전 마지막으로 훑어보기. <span class="o">회색 = 본문</span> → <span class="e">쉬운 말(뜻 잡기)</span> ⇒ <span class="x">시험 말(추상 명사로 압축 · 실제 시험 수준)</span></div>
<table class="ps"><tr><th style="width:12%">지문</th><th style="width:18%">함정(이렇게 읽으면 ✘)</th><th style="width:20%">진짜</th><th>본문 → 쉬운 말 ⇒ 시험 말</th></tr>''' + ''.join(rows) + '</table>'
CSS = '''<style>
@page { size: A4 portrait; margin: 11mm 11mm 12mm; @bottom-center { content: counter(page) ' / ' counter(pages); font-size: 7.5pt; color: #666 } }
body { font-family: 'Noto Sans CJK KR', sans-serif; color: #111; font-size: 9.6pt; line-height: 1.45 }
h1 { font-size: 16pt; margin: 0 0 2mm; border-bottom: 2.5px solid #111; padding-bottom: 1.5mm } h1 b { color: #c2410c }
.pb { page-break-before: always } .sub { color: #555; font-size: 9pt; margin-bottom: 3.5mm }
h2 { font-size: 11.5pt; margin: 0 0 1mm } p { margin: 0 0 1.5mm }
.rule { display: flex; gap: 3mm; border: 1.5px solid #222; border-radius: 3mm; padding: 2.6mm 3mm; margin-bottom: 3mm; page-break-inside: avoid }
.rn { flex: none; background: #c2410c; color: #fff; font-weight: 700; border-radius: 2mm; padding: 1mm 2mm; height: fit-content; font-size: 9pt }
table { border-collapse: collapse; width: 100% } th, td { border: 1px solid #bbb; padding: 1.2mm 1.6mm; vertical-align: top; text-align: left } th { background: #f3f4f6; font-size: 8.6pt }
.ex td { font-size: 8.9pt } .ex td:first-child { width: 17%; font-weight: 700; white-space: nowrap }
.q3 { background: #fff7ed; border: 2px solid #c2410c; border-radius: 3mm; padding: 2.6mm 4mm } .q3 ol { margin: 1mm 0 0 4mm; padding: 0 } .q3 li { margin: 1mm 0; font-size: 10.4pt }
.tm td, .tm th { font-size: 10.4pt; padding: 2.4mm 2.6mm } .tm td:first-child { width: 22%; font-weight: 700; white-space: nowrap } .tm td:last-child { width: 8%; text-align: center; font-size: 13pt }
.rules2 { display: grid; grid-template-columns: 1fr 1fr; gap: 3mm; margin: 4mm 0 } .rules2 div { border: 1.5px solid #222; border-radius: 3mm; padding: 2.6mm 3mm; font-size: 9.8pt }
.tip { background: #fef9c3; border-radius: 3mm; padding: 2.6mm 3.5mm; font-size: 10pt }
.ps td { font-size: 7.9pt; line-height: 1.24; padding: 0.8mm 1.4mm } .ps tr { page-break-inside: avoid } .no { font-weight: 700; white-space: nowrap } .no i { font-weight: 400; color: #666; font-style: normal; font-size: 7.6pt }
.tr { color: #b91c1c } .e { color: #111 } .x { color: #c2410c; font-weight: 700 } .o { color: #6b7280 } .re b { color: #15803d } .o { color: #6b7280 } .n { color: #15803d; font-weight: 700 } 
.k { display: block; font-family: 'Noto Sans CJK KR', sans-serif; font-size: 7pt; color: #6b7280; font-weight: 400; line-height: 1.25; margin: 0 0 0.4mm } td .k, p .k, div .k { } .ex .k, .rules2 .k { display: inline; font-size: 7.6pt } .gap { height: 0.6mm }
.pp { font-family: 'Noto Serif', 'Noto Serif CJK KR', serif }
</style>'''
SUB1 = RANGE + (' · 선택형 + 서술형 · ' if SCH == 'jd1' else ' · 선택형만(서술형 없음) · ') + ('지난 시험에서 실제로 틀린 방식으로 정리' if OWN else '실제 학교 시험(중산고1 1학기 중간)에서 학생들이 틀린 방식으로 정리')
SUB2 = '지난 시험: 17~23번 <b>7문항 연속</b> 오답. 뒤로 갈수록 배점(4.3~4.7점)이 높은데 시간이 모자랐어요.' if OWN else '실제 시험에서는 뒤쪽 빈칸·순서·요약·장문이 배점이 가장 높은데, 시간이 모자라 여기서 무너지는 경우가 많아요.' + (' 이번 시험은 <b>선택형 %d문항</b>이에요.' % NQ if NQ else '')
Q40 = ('%d번' % round(NQ * 0.4)) if NQ else '문항 수의 40%'
if SCH == 'jd1':
    P2 = P2.replace('<div class="tip">', '<div class="tip"><b>서술형이 있으면:</b> 객관식은 <b>35분</b> 안에 끝내고, 서술형 10분 + 마킹·검토 5분. 서술형은 답부터 쓰고 철자·어형은 마지막에 확인!<br>')
for k, v in {'__NAME__': NAME, '__SUB1__': SUB1, '__SUB2__': SUB2, '__EXH__': '지난 시험' if OWN else '실제 시험 예', '__PICK__': '내가 고른 것 ✘' if OWN else '많이 고른 함정 ✘', '__Q40__': Q40}.items():
    P1 = P1.replace(k, v); P2 = P2.replace(k, v); P3 = P3.replace(k, v)
doc = '<!DOCTYPE html><html><head><meta charset="utf-8">' + CSS + '</head><body>' + P1 + P2 + P3 + '</body></html>'
hp = OUT + '/last_%s.html' % SCH; open(hp, 'w').write(doc)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(); pg.goto('file://' + hp); pg.wait_for_timeout(800)
    pg.pdf(path=OUT + '/%s_시험직전_꼭보고갈_프린트_%s.pdf' % (NAME, FTAG), format='A4', prefer_css_page_size=True, print_background=True); b.close()
print('ok')
