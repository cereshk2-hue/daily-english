# 12/6 중산고1 시험 전날 '읽기만 하는' 1시간 정리 — 머리 쓰는 문제 없음. 지문마다 한 마디(우리말) + 시험에 나올 말(영어+해석), 큰 글씨
import sys, re, html, os
sys.path.insert(0, '/home/claude/srcrepo/print/js1cheat'); sys.path.insert(0, '/home/claude/srcrepo/print/js1last')
import data, ent
E = lambda s: html.escape(s, quote=False); TAG = lambda x: re.sub(r'<[^>]+>', '', x)
CIR = lambda x: x.replace('❶❷', '1·2').replace('❹❺', '4·5').replace('❸', '3')
OUT = '/home/claude/out/js1hour'; os.makedirs(OUT, exist_ok=True)
cards = []
for c in data.C:
    no = c['no']; trap, real = data.SUM[no]; o, ok, e, ek, x, xk = ent.JS1[no]
    lab = CIR(('YBM ' + no) if '과' in no else ('9월 ' + no + '번'))
    cards.append('<div class="cd"><div class="hd"><b>%s</b> <span>%s</span> <em>☐</em></div><p class="one">%s</p><p class="ex">시험엔 → <b>%s</b><br><span>%s</span></p></div>' % (lab, c['ty'], TAG(real), E(x), xk))
CSS = '''@page { size: A4; margin: 10mm 10mm 11mm; @bottom-center { content: counter(page) ' / ' counter(pages); font-size: 8pt } }
body { font-family: 'Noto Sans CJK KR', sans-serif; color: #111 } h1 { font-size: 17pt; margin: 0 0 1.5mm } h1 b { color: #c2410c }
.how { font-size: 11pt; background: #fff7ed; border: 2px solid #c2410c; border-radius: 3mm; padding: 2.5mm 4mm; margin-bottom: 3mm; line-height: 1.6 }
.grid { display: grid; grid-template-columns: 1fr 1fr; gap: 2.6mm }
.cd { border: 1.4px solid #333; border-radius: 2.5mm; padding: 2mm 3mm; break-inside: avoid } .hd { font-size: 10pt; display: flex; gap: 2mm; align-items: baseline } .hd span { color: #777; font-size: 8.5pt } .hd em { margin-left: auto; font-style: normal; font-size: 12pt }
.one { font-size: 11.5pt; font-weight: 700; margin: 1mm 0; line-height: 1.4 } .ex { font-size: 9pt; margin: 0; color: #374151; line-height: 1.35 } .ex b { font-family: 'Noto Serif', serif; color: #9a3412 } .ex span { font-size: 8.5pt; color: #6b7280 }
.end { font-size: 12pt; line-height: 1.8; border: 2px solid #111; border-radius: 3mm; padding: 3mm 5mm; margin-top: 4mm }'''
doc = ('<!doctype html><html><head><meta charset="utf-8"><style>%s</style></head><body><h1>중산고1 내일 시험 — <b>읽기만 하는</b> 1시간 정리</h1>'
       '<div class="how">① 처음부터 끝까지 <b>소리 내어</b> 한 번 읽기 (25분) → ② 헷갈리거나 기억 안 났던 지문에 ☐ 체크 → ③ 체크한 것만 한 번 더 읽기 (15분) → ④ 맨 끝 3줄 읽고 끝!</div>'
       '<div class="grid">%s</div><div class="end"><b>내일 시험장에서 딱 3가지</b><br>① 본문 단어가 그대로 많은 선지는 일단 의심 — 정답은 어려운 말로 <b>바꿔 말한</b> 것<br>② 선지 보기 전에 <b>좋다는 건지 / 문제라는 건지</b> 한 마디로 정하기<br>③ 2분 넘으면 ☆ 하고 넘어가기 · <b>47분에 무조건 마킹</b></div></body></html>') % (CSS, ''.join(cards))
hp = OUT + '/read.html'; open(hp, 'w', encoding='utf-8').write(doc)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(); pg.goto('file://' + hp); pg.wait_for_timeout(600)
    pg.pdf(path=OUT + '/중산고1_시험전날_읽기만하는_정리.pdf', format='A4', prefer_css_page_size=True, print_background=True); b.close()
print('ok')
