# 12/8 중산중2 시험 직전 '꼭 보고 갈' 통합 프린트 — 읽기만 하는 정리지 (6과 대화 · 7과 대화/본문 · 외부지문 · 8과 본문 · 문법 · 학습지 함정 · 틀린 문장→바른 문장)
# 공용(중산중1·2 · 심학중1 통합 프린트): CSS · top · lines · table · fix · render, 영어 원문은 chk 대조
import sys, html, re
sys.path.insert(0, '/home/claude/srcrepo/gen/jsw')
from common import chk
E = lambda s: html.escape(s, quote=False)
def O(*ss):  # 원문 문장(대조)
    chk(*ss); return ss
CSS = '''@page { size: A4; margin: 9mm 10mm 11mm }
* { box-sizing: border-box } body { font-family: 'Noto Sans CJK KR', sans-serif; color: #1d1b17; font-size: 8.9pt; line-height: 1.42; margin: 0 }
.pg { page-break-after: always } .pg:last-child { page-break-after: auto }
.top { display: flex; justify-content: space-between; align-items: flex-end; border-bottom: 2.5px solid #1d1b17; padding-bottom: 1.2mm; margin-bottom: 2.2mm }
.top b { font-size: 14pt } .top span { font-size: 8.2pt; color: #555 }
h2 { font-size: 10.6pt; margin: 2.4mm 0 1.2mm; padding: .8mm 2mm; background: #1d1b17; color: #fff; border-radius: 1.2mm; display: inline-block }
h3 { font-size: 9.4pt; margin: 1.8mm 0 .8mm; color: #9a3412 }
.en { font-family: 'Liberation Serif', 'Noto Serif CJK KR', serif; font-size: 9.6pt }
.ko { color: #555; font-size: 8pt }
table { width: 100%; border-collapse: collapse; margin: .6mm 0 1.6mm } td, th { border: 1px solid #bbb; padding: .9mm 1.5mm; vertical-align: top } th { background: #f1ede4; font-size: 8.4pt; text-align: left }
.trap { color: #b91c1c; font-weight: 700 } .ok { color: #15803d; font-weight: 700 }
.two { columns: 2; column-gap: 6mm } .two > * { break-inside: avoid }
.box { border: 1.5px solid #c2410c; border-radius: 1.5mm; padding: 1.4mm 2.4mm; margin: 1.2mm 0; break-inside: avoid }
.mini { font-size: 8pt } ul { margin: .4mm 0 .8mm 4.5mm; padding: 0 } li { margin: .3mm 0 }
.star { color: #c2410c } .tag { display: inline-block; font-size: 7.4pt; border: 1px solid #c2410c; color: #c2410c; border-radius: 1mm; padding: 0 1mm; margin-right: 1mm }
'''
def top(t, sub): return '<div class="top"><b>%s</b><span>%s</span></div>' % (t, sub)
def lines(*rows):  # (영어 원문, 우리말, 포인트)
    out = ['<table><tr><th style="width:52%">이 문장은 꼭!</th><th style="width:24%">뜻</th><th>시험 포인트</th></tr>']
    for en, ko, pt in rows:
        chk(re.sub('<[^>]+>', '', en)); out.append('<tr><td class="en">%s</td><td class="ko">%s</td><td class="mini">%s</td></tr>' % (en, ko, pt))
    return ''.join(out) + '</table>'

def render(P, name, foot):
    import os
    out = '<!doctype html><html><head><meta charset="utf-8"><style>%s</style></head><body>%s</body></html>' % (CSS, ''.join('<div class="pg">%s</div>' % p for p in P))
    OUT = '/home/claude/out/js2last'; os.makedirs(OUT, exist_ok=True)
    open(OUT + '/%s.html' % name, 'w', encoding='utf-8').write(out)
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(); pg.goto('file://' + OUT + '/%s.html' % name); pg.wait_for_timeout(400)
        pg.pdf(path=OUT + '/%s.pdf' % name, format='A4', print_background=True, display_header_footer=True, header_template='<div></div>',
               footer_template='<div style="width:100%%;text-align:center;font-size:7.5pt">%s · <span class="pageNumber"></span>/<span class="totalPages"></span></div>' % foot, margin={'top': '9mm', 'bottom': '11mm', 'left': '10mm', 'right': '10mm'})
        b.close()
def table(head, rows):  # rows: (이름, 설명, 원문 튜플, 포인트)
    return '<table><tr>%s</tr>%s</table>' % (''.join('<th>%s</th>' % h for h in head), ''.join('<tr><td style="width:13%%"><b>%s</b></td><td style="width:14%%" class="mini">%s</td><td class="en" style="width:43%%">%s</td><td class="mini">%s</td></tr>' % (n, w, '<br>'.join(E(x) for x in O(*s)), t) for n, w, s, t in rows))
def fix(rows):
    return '<table><tr><th style="width:42%">✘ 이렇게 쓰면 틀림</th><th style="width:42%">✔ 바른 문장</th><th>이유</th></tr>' + ''.join('<tr><td class="en"><span class="trap">✘</span> %s</td><td class="en"><span class="ok">✔</span> %s</td><td class="mini">%s</td></tr>' % (E(a), b, c) for a, b, c in rows) + '</table>'
