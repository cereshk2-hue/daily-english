# 12/6 중산고1 시험 직전 '꼭 보고 들어갈' 프린트 — 1학기 중간 오답 분석(17~23 연속 오답, 바꿔 말한 정답·방향 놓침) 보완
# 1쪽: 실수 방지 3원칙(학생 실제 오답 예) + 3초 질문 / 2쪽: 시간 배분(선택형만, 서술형 없음) / 3~4쪽: 범위 24지문 함정 vs 진짜 + 바꿔 말하기
import sys, re, html
sys.path.insert(0, '/home/claude/srcrepo/print/js1cheat'); sys.path.insert(0, '/home/claude/srcrepo/gen/blank')
import data, items_js1
OUT = '/home/claude/out/js1last'; import os; os.makedirs(OUT, exist_ok=True)
E = lambda s: html.escape(s, quote=False)
def key_of(src):
    s = src.replace('9월 ', '').replace('YBM ', '').replace('41~42', '41·42'); return s
PAIR = {key_of(t[0]): t[9] for t in items_js1.I}
MINE = {  # 빈칸 세트에 없는 지문: 본문 표현 → 시험에 나올 바꿔 말한 표현
 '18': 'extend the library\'s operating hours to 7 p.m. → keep the library open later in the evening',
 '19': 'a little rush of excitement, knowing I was in → thrilled to learn she had been chosen',
 '22': 'profound mental health benefits → it heals the mind as well as the body',
 '26': 'helped make laws that protect marine mammals → contributed to legal protection for sea animals',
 '35': '"making intelligent machines" → building machines that can think',
 '36': 'acts as a holding tank → serves as a water-storage space / reabsorb → take back in',
 '38': 'like using a word processing program → any part can be reached and fixed without starting over',
 '3과 ❶❷': 'had the strength to make her own way → was determined to carve out her own path',
 '3과 ❹❺': 'refused to be limited by society\'s expectations → would not let others\' prejudice set her limits',
}
assert set(MINE) & set(PAIR) == set()
KO = {
 '18': [('도서관 운영 시간을 오후 7시까지 연장하다', '저녁에 도서관을 더 늦게까지 열어 두다')],
 '19': [('합격했다는 걸 알고 살짝 밀려온 설렘', '자신이 뽑혔다는 걸 알고 몹시 기뻐한')],
 '20': [('수업의 나머지 시간의 분위기를 정하다', '수업 전체가 어떻게 흘러갈지 결정하다')],
 '21': [('너는 그것들을 빌린다', '그것들은 너에게 잠시 빌려준 것일 뿐이다')],
 '22': [('정신 건강에 주는 깊은 이점', '몸뿐 아니라 마음도 치유한다')],
 '23': [('우리의 현재 감각이 닿는 범위를 넓히는 것', '기존 감각이 담당할 수 있는 범위를 넓히는 것')],
 '24': [('법적 필요의 결과', '법이 요구하는 것의 부산물'), ('~이 …을 이끌었다는 증거가 아닌', '원인이라는 증거가 아니라')],
 '26': [('해양 포유동물을 보호하는 법을 만드는 데 도움을 주었다', '바다 동물의 법적 보호에 기여했다')],
 '29': [('어떤 가젤 종도 가축화된 적이 없다', '가젤은 한 번도 가축이 되지 않았다')],
 '30': [('우리는 덜 나누고 싶어 한다', '우리는 주기를 더 꺼리게 된다')],
 '31': [('개인의 기본 행복 수준으로 돌아가다', '평소의 행복 수준으로 다시 자리 잡다')],
 '32': [('부족한 잠을 기록하다', '놓친 잠이 얼마인지 측정하다'), ('잠을 유발하다', '잠들게 하다')],
 '33': [('불확실성의 중요성은 상대적이다', '그것이 얼마나 중요한지는 상황에 달려 있다')],
 '34': [('화석연료 없이는 일어날 수 없다', '자신이 대체하려는 바로 그 연료에 크게 의존한다')],
 '35': [('"지능 있는 기계를 만드는 것"', '생각할 수 있는 기계를 만드는 것')],
 '36': [('저장 탱크 역할을 한다', '물 저장 공간 역할을 한다'), ('다시 흡수하다', '다시 받아들이다')],
 '37': [('움직임과 반대 방향으로 작용하는', '가는 방향을 거슬러 당기는')],
 '38': [('워드 프로세서를 쓰는 것과 같은', '처음부터 다시 하지 않고 어느 부분이든 찾아 고칠 수 있는')],
 '39': [('어떤 결과는 꼭 필요하다', '그녀의 행동이 실제로 무언가를 이뤄 내야 한다')],
 '40': [('카메라처럼 보는 능력을 방해하다', '렌즈처럼 중립적으로 보지 못하게 하다')],
 '41·42': [('편안한 환경을 조성하다', '느긋한 분위기를 만들다'), ('서두를 필요가 없다고 느끼다', '조급하지 않다고 느끼다')],
 '3과 ❶❷': [('스스로 길을 개척할 힘이 있었다', '자신만의 길을 개척하기로 굳게 결심했다')],
 '3과 ❸': [('아무도 묻지 않았던 질문을 함으로써', '모두가 당연하게 여기던 것에 과감히 맞섬으로써')],
 '3과 ❹❺': [('사회의 기대에 의해 한계 지어지기를 거부했다', '다른 사람들의 편견이 자신의 한계를 정하게 두지 않았다')],
}
assert set(KO) == {c['no'] for c in data.C}
rows = []
for c in data.C:
    no = c['no']; p = PAIR.get(no) or MINE[no]
    trap, real = data.SUM[no]
    a, b = p.split(' → ', 1) if ' / ' not in p else (None, None)
    segs = []; parts = p.split(' / '); assert len(parts) == len(KO[no]), no
    for part, (kx, ky) in zip(parts, KO[no]):
        x, y = part.split(' → ')
        segs.append('<span class="o">%s</span><span class="k">%s</span> → <span class="n">%s</span><span class="k">%s</span>' % (E(x.strip()), kx, E(y.strip()), ky))
    t = ('YBM ' + no) if '과' in no else ('9월 ' + no)
    rows.append('<tr><td class="no">%s<br><i>%s</i></td><td class="tr">✘ %s</td><td class="re">✔ %s</td><td class="pp">%s</td></tr>' % (t, c['ty'], trap, real, '<div class="gap"></div>'.join(segs)))
assert len(rows) == 24, len(rows)
P1 = '''
<h1>중산고1 시험 직전 <b>꼭 보고 들어갈</b> 프린트</h1>
<div class="sub">9월 모고 + YBM 3과 · 선택형만(서술형 없음) · 지난 시험에서 실제로 틀린 방식으로 정리</div>
<div class="rule"><div class="rn">원칙 ①</div><div><h2>본문 단어가 많은 선지는 일단 의심!</h2>
<p>정답은 거의 항상 <b>본문 단어 없이 바꿔 말한</b> 선지예요. 본문 단어를 그대로 많이 가진 선지는 <b>함정</b>일 때가 많아요.</p>
<table class="ex"><tr><th>지난 시험</th><th>내가 고른 것 ✘</th><th>정답 ✔</th></tr>
<tr><td>17번 빈칸</td><td>본문의 <i>efficiently</i><span class="k">(효율적으로)</span>가 그대로 들어 있는 ②</td><td>본문 단어 없이 '세상을 있는 그대로 보지 않는다'고 바꿔 말한 ①</td></tr>
<tr><td>2번 일치</td><td><i>jet propulsion · patents · supernova</i><span class="k">(제트 추진 · 특허 · 초신성)</span>를 섞어 놓은 ⑤</td><td>'developed jet engines' → <i>worked on jet engines</i><span class="k">(제트 엔진을 연구했다)</span> ④</td></tr>
<tr><td>14번 빈칸</td><td>그럴듯한 <i>technical innovation</i><span class="k">(기술 혁신)</span></td><td>'환경을 해친다' → <i>ecological burden</i><span class="k">(생태적 부담)</span></td></tr></table></div></div>
<div class="rule"><div class="rn">원칙 ②</div><div><h2>선지 보기 전에 글의 방향(+ / −)부터!</h2>
<p>첫 두 줄과 <b>However · But · Instead</b> 뒤를 읽고, 필자가 <b>좋다는 건지 / 문제라는 건지</b> 한 단어로 정해요. 방향이 반대인 선지는 단어가 아무리 비슷해도 지워요.</p>
<table class="ex"><tr><th>지난 시험</th><th>내가 고른 것 ✘</th><th>왜 틀렸나</th></tr>
<tr><td>8번 제목</td><td>장애인을 <b>돕는</b> 디지털 기술(+)</td><td>글은 장애인의 필요가 <b>소외돼 왔다</b>(−) → 정답 'Missing Piece'<span class="k">(빠진 조각)</span></td></tr>
<tr><td>21번 요약</td><td><i>physical power</i><span class="k">(신체적 힘)</span></td><td>글은 '<b>정신적</b> 준비'가 핵심 → <i>mental discipline</i><span class="k">(정신적 단련)</span></td></tr>
<tr><td>6번 주제</td><td>언어 습득(아기 옹알이)</td><td>예시 하나일 뿐, 글 전체는 '<b>관찰 학습</b>'</td></tr></table></div></div>
<div class="rule"><div class="rn">원칙 ③</div><div><h2>일치·불일치는 '반대말 바꿔치기'를 찾아라!</h2>
<p>선지를 본문 문장과 <b>한 단어씩</b> 맞대 보세요. 특히 <b>동사</b>와 <b>few · never · only · new · replace</b> 같은 말이 뒤집혀 있어요.</p>
<table class="ex"><tr><th>지난 시험</th><th>본문</th><th>선지(바꿔치기)</th></tr>
<tr><td>23번</td><td>내 안의 생각을 <b>다시 켠다</b>(relighting one's own)</td><td><b>새</b> 생각이 <b>대신한다</b>(new … replace) → 불일치 ⑤</td></tr>
<tr><td>22번</td><td>질병을 <b>거의 앓지 않았다</b>(suffered very few)</td><td>질병에 <b>취약했다</b> → 불일치 ②</td></tr></table></div></div>
<div class="q3"><h2>답 고르기 직전 3초 질문</h2><ol>
<li>이 선지에 <b>본문 단어가 몇 개</b>? 많으면 → 한 번 더 의심</li>
<li>선지의 <b>방향(+ / −)</b>이 글과 같은가?</li>
<li>본문의 <b>어느 문장</b>이 이 말을 하는지 <b>손가락으로 짚을 수 있나</b>? 못 짚으면 → 버림</li></ol></div>
'''
P2 = '''
<h1 class="pb">시간 배분 — <b>뒤쪽 문제를 지켜라</b></h1>
<div class="sub">지난 시험: 17~23번 <b>7문항 연속</b> 오답. 뒤로 갈수록 배점(4.3~4.7점)이 높은데 시간이 모자랐어요.</div>
<table class="tm"><tr><th>시계</th><th>할 일</th><th>체크</th></tr>
<tr><td>시작 ~ 2분</td><td>OMR에 이름·번호 먼저 → 시험지 전체 훑기(문항 수·장문 위치 확인)</td><td>□</td></tr>
<tr><td>~ 15분</td><td>앞쪽(일치·요지·주제·제목·어법·어휘) <b>문항 수의 40%</b>까지</td><td>□</td></tr>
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
P3 = '''<h1 class="pb">범위 24지문 — <b>함정 방향 ✘ vs 진짜 방향 ✔</b> + 바꿔 말하기</h1>
<div class="sub">시험장 가기 전 마지막으로 훑어보기. <span class="o">회색 = 본문 표현</span> → <span class="n">초록 = 시험에 나올 바꿔 말한 표현</span></div>
<table class="ps"><tr><th style="width:12%">지문</th><th style="width:21%">함정(이렇게 읽으면 ✘)</th><th style="width:24%">진짜</th><th>본문 → 바꿔 말하기</th></tr>''' + ''.join(rows) + '</table>'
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
.tr { color: #b91c1c } .re b { color: #15803d } .o { color: #6b7280 } .n { color: #15803d; font-weight: 700 } 
.k { display: block; font-family: 'Noto Sans CJK KR', sans-serif; font-size: 7pt; color: #6b7280; font-weight: 400; line-height: 1.25; margin: 0 0 0.4mm } td .k, p .k, div .k { } .ex .k, .rules2 .k { display: inline; font-size: 7.6pt } .gap { height: 0.6mm }
.pp { font-family: 'Noto Serif', 'Noto Serif CJK KR', serif }
</style>'''
doc = '<!DOCTYPE html><html><head><meta charset="utf-8">' + CSS + '</head><body>' + P1 + P2 + P3 + '</body></html>'
hp = OUT + '/last.html'; open(hp, 'w').write(doc)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(); pg.goto('file://' + hp); pg.wait_for_timeout(800)
    pg.pdf(path=OUT + '/중산고1_시험직전_꼭보고갈_프린트_9월모고_YBM3과.pdf', format='A4', prefer_css_page_size=True, print_background=True); b.close()
print('ok')
