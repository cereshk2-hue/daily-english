# 12/10 저동고1 모의고사(10월 고1 학평 20~24·28~40) 시험 직전 꼭 볼 것 v2 — 10/15 실제 시험 출제 공식 반영
# 내용 데이터 = print/js1cheat/jd1.py (원문 대조 끝난 세계관 데이터) 재사용
import sys, os, re, html
sys.path.insert(0, '/home/claude/srcrepo/print/js1cheat')
import jd1
from playwright.sync_api import sync_playwright
PRED = {'주장': '빈칸 · 어휘 · 요약 · 순서', '요지': '요약 · 빈칸 · 어휘 · 순서', '주제': '빈칸 · 어휘 · 함축 · 삽입', '제목': '어휘 · 빈칸 · 함축 · 순서',
        '함축': '순서 · 제목 · 빈칸', '안내문': '방송문 빈칸 (A)(B) · 불일치(우리말 선지)', '어법': '불일치 · 제목 · 빈칸', '어휘': '주제 · 어법 · 빈칸 · 요지',
        '빈칸': '주제·제목·요지 (빈칸 채운 원문으로!) · 함축 · 논술 빈칸 영작', '무관': '요지 · 불일치 · 빈칸', '순서': '어휘 · 삽입 · 요지 (이어 붙인 원문으로!)',
        '삽입': '빈칸 · 불일치 · 순서 (문장 넣은 원문으로!)', '요약': '무관한 문장 · 논술 마지막 문장 영작'}
X = [x for x in jd1.X if x[0]['ty'] != '교과서']
assert len(X) == 18
cards = ''
for d, fe, gv, t, a, r in X:
    no, ty = d['no'], d['ty']
    flow = ''.join('<li>%s</li>' % f for f in d['flow'])
    para = ''.join('<div class="pp">%s</div>' % p for p in t['p'])
    syn = ' · '.join('<b>%s</b> = %s <span class="k">(%s)</span>' % s for s in t['sy'][:3])
    traps = ''.join('<div class="tr"><span class="x">✘</span> %s <span class="k">— %s</span></div>' % (html.escape(s), w) for s, w in a['S'][:3])
    gram = ''.join('<div class="gr">%s <span class="ok">%s</span></div>' % (g[1], g[3]) for g in gv['s'][:2])
    voc = ' · '.join('<b>%s</b> %s <span class="x">(✘ %s)</span>' % (v[0], v[2], v[1]) for v in gv['v'][:3])
    cau = ''.join('<li>%s</li>' % c for c in t['c'])
    cards += f'''<div class="card"><div class="ch"><span class="no">10월 {no}</span><span class="ti">{d["ti"]}</span><span class="pr">원래 <b>{ty}</b> → 이렇게 나올 수 있어요: {PRED[ty]}</span></div>
<div class="one"><span class="lb">한 줄 요지</span> {d["sum"][1]}<br><span class="en">{d["en"]}</span></div>
<div class="row"><div class="c1"><span class="lb">흐름</span><ol>{flow}</ol></div>
<div class="c2"><span class="lb">핵심 문장 (영작·빈칸 1순위)</span><div class="key">{t["k"]}</div><div class="k">{t["kt"]}</div>
<span class="lb">시험 말로 바꾸면</span>{para}<div class="syn">{syn}</div></div></div>
<div class="row"><div class="c1"><span class="lb">함정 선지</span>{traps}<span class="lb">조심</span><ul>{cau}</ul></div>
<div class="c2"><span class="lb">어법</span>{gram}<span class="lb">어휘</span><div class="syn">{voc}</div></div></div></div>'''
CSS = '''<style>@page{size:A4;margin:9mm 9mm 11mm;@bottom-center{content:counter(page) ' / ' counter(pages);font-size:8pt}}*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Noto Sans KR',sans-serif;font-size:8.6pt;line-height:1.45;color:#111}
h1{font-size:16pt;font-weight:800;text-align:center;margin-bottom:1mm}.sub{text-align:center;font-size:9pt;color:#444;margin-bottom:3mm}
h2{font-size:11pt;font-weight:800;margin:3mm 0 1.5mm;border-left:4px solid #ea580c;padding-left:2mm}
table.t{border-collapse:collapse;width:100%;margin:1mm 0 2mm}table.t td,table.t th{border:1px solid #999;padding:1mm 1.5mm;font-size:8.8pt;text-align:center}table.t th{background:#fff1e6}
.rule{border:1.5px solid #ea580c;border-radius:2mm;padding:2mm 3mm;margin:1.5mm 0;font-size:9.2pt}.rule b.n{color:#ea580c;font-size:11pt;margin-right:1mm}
.card{border:1px solid #444;border-radius:1.5mm;margin:0 0 3mm;break-inside:avoid;padding:0 0 1.5mm}
.ch{background:#1e293b;color:#fff;padding:1.2mm 2.5mm;display:flex;gap:3mm;align-items:baseline;flex-wrap:wrap}.ch .no{font-weight:800;font-size:11pt}.ch .ti{font-weight:700;font-size:10pt}.ch .pr{font-size:8.3pt;margin-left:auto;color:#fed7aa}
.one{padding:1.2mm 2.5mm;background:#fff7ed;border-bottom:1px solid #ddd}.en{font-family:'Noto Serif',serif;font-style:italic;color:#333}
.row{display:flex;gap:3mm;padding:1mm 2.5mm 0}.c1{flex:1}.c2{flex:1.1}
.lb{display:inline-block;font-weight:800;font-size:8pt;color:#fff;background:#ea580c;border-radius:1mm;padding:0 1.5mm;margin:1mm 0 .5mm}
ol,ul{margin-left:4.5mm}li{margin:.2mm 0}.key{font-family:'Noto Serif',serif;font-weight:700;font-size:9.2pt;line-height:1.4}.k{color:#555;font-size:8.2pt}
.pp{font-family:'Noto Serif',serif}.syn{font-size:8.2pt}.tr{margin:.3mm 0}.x{color:#be123c;font-weight:700}.ok{color:#0f766e}.gr{font-family:'Noto Serif',serif;margin:.4mm 0}.gr .ok{font-family:'Noto Sans KR';font-size:8pt}
u{text-decoration:underline;text-decoration-color:#ea580c;text-decoration-thickness:1.5px}
</style>'''
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;700;800&family=Noto+Serif:ital,wght@0,400;0,700;1,400&display=swap" rel="stylesheet">'
P1 = '''<h1>저동고1 모의고사 · 시험 직전 꼭 보고 갈 것</h1><div class="sub">2026 고1 10월 학평 20~24 · 28~40번 (18지문) · <b>10/15 실제 시험지를 범위와 대조해서 찾은 저동고 출제 공식</b> 반영</div>
<h2>10/15 시험에서 실제로 이렇게 바뀌었어요</h2>
<table class="t"><tr><th>원래 모의고사 유형</th><td>순서</td><td>제목</td><td>삽입</td><td>요약</td><td>함축</td><td>순서</td><td>요지</td><td>안내문</td></tr>
<tr><th>저동고 시험에서</th><td>어휘</td><td>어휘</td><td>빈칸</td><td>무관한 문장</td><td>순서</td><td>삽입</td><td>요약</td><td>방송문 빈칸 · 불일치</td></tr></table>
<div class="rule"><b class="n">①</b> <b>원래 유형 그대로는 거의 안 나와요.</b> 빈칸이었던 지문은 주제·제목으로, 제목이었던 지문은 어휘·빈칸으로 나와요. 지문마다 아래 <b>"이렇게 나올 수 있어요"</b>를 먼저 보세요.</div>
<div class="rule"><b class="n">②</b> <b>빈칸·순서·삽입 지문은 정답을 채운 원문으로 실려요.</b> 빈칸 자리 문장 = 그 글의 핵심 → 주제·제목 정답이 되고, 논술 영작으로도 나와요. 아래 <b>핵심 문장</b>은 영어로 쓸 수 있게!</div>
<div class="rule"><b class="n">③</b> <b>선지는 거의 영어 + 바꿔 말하기.</b> 본문 단어를 그대로 많이 가진 선지는 일단 의심하고, <b>"시험 말로 바꾸면"</b>에 있는 표현을 찾으세요.</div>
<div class="rule"><b class="n">④</b> <b>방향부터 정하기.</b> 첫 두 줄과 However · But · Instead 뒤에서 필자가 좋다는 건지(+) 문제라는 건지(−) 정하고, 방향이 반대인 선지는 지워요.</div>
<div class="rule"><b class="n">⑤</b> <b>논술 4종</b>: 마지막 문장 영작(보기 + 본문 단어 1개 추가) · 빈칸 영작(형태 변형 X) · 바꿔 쓴 글 + (A)(B) 영작 · 교과서 우리말 → 영작. 보기 단어는 <b>섞여서</b> 나와요 → 핵심 문장 어순을 외워 두기.</div>
<div class="rule"><b class="n">⑥</b> 10/15 시험은 범위 모의 지문의 <b>약 72%</b>가 나왔어요. 18지문 모두 "한 줄 요지 + 핵심 문장"까지는 꼭!</div>'''
ov = '<h2>18지문 한눈에 — 원래 유형 → 예상 변형</h2><table class="t"><tr><th>번호</th><th>한 줄 제목</th><th>원래</th><th>이렇게 나올 수 있어요</th></tr>' + ''.join('<tr><td>%s</td><td style="text-align:left">%s</td><td>%s</td><td style="text-align:left">%s</td></tr>' % (x[0]['no'], x[0]['ti'], x[0]['ty'], PRED[x[0]['ty']]) for x in X) + '</table>'
P1 = P1 + ov
doc = '<!doctype html><html><head><meta charset="utf-8">' + FONTS + CSS + '</head><body>' + P1 + '<div style="break-before:page"></div>' + cards + '</body></html>'
OUT = '/home/claude/out/js1last/'; os.makedirs(OUT, exist_ok=True)
name = '저동고1_모의고사_시험직전_꼭볼것_10월모고_출제공식.pdf'
open(OUT + name.replace('.pdf', '.html'), 'w', encoding='utf-8').write(doc)
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(); pg.goto('file://' + OUT + name.replace('.pdf', '.html')); pg.wait_for_timeout(1500)
    pg.pdf(path=OUT + name, prefer_css_page_size=True, print_background=True); b.close()
print(OUT + name)
