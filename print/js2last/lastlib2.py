# 시험 직전 프린트 v2 — 대화문·본문 '전체'를 맥락째로 + 뜻 주의(✘→✔) + 쓰면서 외우기 칸
import sys, html, re, json, subprocess, os
E = html.escape
def days(U):
    return {d['id']: d for d in json.loads(subprocess.check_output(['node', '-e', "global.window={};require('/home/claude/proj/data/%s.js');process.stdout.write(JSON.stringify(window.PKG.days))" % U]))}
CSS = '''@page { size: A4; margin: 9mm 10mm 11mm }
* { box-sizing: border-box } body { font-family: 'Noto Sans CJK KR', sans-serif; color: #1d1b17; font-size: 8.8pt; line-height: 1.38; margin: 0 }
.pg { page-break-after: always } .pg:last-child { page-break-after: auto }
.top { display: flex; justify-content: space-between; align-items: flex-end; border-bottom: 2.5px solid #1d1b17; padding-bottom: 1.2mm; margin-bottom: 2.2mm }
.top b { font-size: 13.5pt } .top span { font-size: 8pt; color: #555 }
h2 { break-after: avoid; font-size: 10.4pt; margin: 2.2mm 0 1.2mm; padding: .7mm 2.2mm; background: #1d1b17; color: #fff; border-radius: 1.2mm; display: inline-block }
.cols { columns: 2; column-gap: 5mm } .card { break-inside: avoid; border: 1px solid #b9b2a3; border-radius: 1.6mm; margin: 0 0 2.2mm; overflow: hidden }
.card .h { background: #f1ede4; padding: .9mm 2mm; font-weight: 700; font-size: 9pt } .card .h small { font-weight: 400; color: #6b6355; font-size: 7.8pt; display: block }
.card .b { padding: 1mm 2mm 1.2mm } .ln { display: flex; gap: 1.6mm; margin: .5mm 0 } .sp { flex: 0 0 auto; min-width: 9mm; font-weight: 700; color: #6b6355; font-size: 8pt; padding-top: .3mm }
.en { font-family: 'Liberation Serif', 'Noto Serif CJK KR', serif; font-size: 10pt; line-height: 1.3 } .ko { display: block; color: #6b6355; font-size: 7.7pt; line-height: 1.25 }
.hl { font-weight: 700; background: #fff0dc; border-bottom: 1.6px solid #ea580c; padding: 0 .4mm } .num { color: #c2410c; font-weight: 700; font-size: 8pt; vertical-align: super; margin-left: .3mm }
.lb { font-weight: 700; color: #9a3412; font-size: 8.4pt; margin: 1.4mm 0 .4mm; break-after: avoid }
table { width: 100%; border-collapse: collapse; margin: .6mm 0 1.6mm; break-inside: avoid } td, th { border: 1px solid #bbb; padding: .9mm 1.6mm; vertical-align: middle } th { background: #f1ede4; font-size: 8.2pt; text-align: left }
.warn td.x { color: #b91c1c } .warn td.o { color: #15803d; font-weight: 700 } .warn td.e { font-family: 'Liberation Serif', serif; font-size: 9.8pt; font-weight: 700; white-space: nowrap }
.wr td.e { font-family: 'Liberation Serif', serif; font-size: 9.8pt; width: 36% } .wr td.k { width: 20%; font-size: 8.2pt } .wr td.w { border-bottom: 1px solid #999; height: 7.5mm }
.box { border: 1.5px solid #c2410c; border-radius: 1.5mm; padding: 1.4mm 2.4mm; margin: 1.2mm 0; break-inside: avoid } .mini { font-size: 8pt }
.two { columns: 2; column-gap: 6mm } .two > * { break-inside: avoid } ul { margin: .4mm 0 .8mm 4.5mm; padding: 0 } li { margin: .3mm 0 }
.trap { color: #b91c1c; font-weight: 700 } .ok { color: #15803d; font-weight: 700 } h3 { font-size: 9.2pt; margin: 1.4mm 0 .6mm; color: #9a3412 }
.ctx { font-size: 8pt; color: #9a3412; margin: .6mm 0 0; border-top: 1px dashed #d6cfc0; padding-top: .6mm }
'''
def top(t, sub): return '<div class="top"><b>%s</b><span>%s</span></div>' % (t, sub)
def mark(en, hl):
    s = E(en)
    for ph, n in hl:
        p = E(ph)
        if p in s: s = s.replace(p, '<span class="hl">%s</span>%s' % (p, '<span class="num">%s</span>' % n if n else ''), 1)
    return s
def dlg(D, ids, hl=(), ctx=None, title=None):
    """대화문 전체: '#' 헤더마다 카드 하나. ctx = {헤더 일부: '이 대화의 포인트'}"""
    ctx = ctx or {}; cards = []; cur = None
    def close():
        if cur: cards.append('<div class="card"><div class="h">%s%s</div><div class="b">%s%s</div></div>' % (cur[0], cur[1], ''.join(cur[2]), cur[3]))
    for i in ids:
        for r in D[i]['passage']:
            sp, en, ko = (r + ['', '', ''])[:3]
            if sp == '#':
                close(); lab = en.split(' · ', 1); key = [k for k in ctx if k in en]
                c = ctx[key[0]] if key else ('', '')
                cur = [E(lab[-1]) if len(lab) > 1 else E(en), '<small>%s</small>' % c[0] if c[0] else '', [], '<div class="ctx">▶ %s</div>' % c[1] if c[1] else '']
                cur[0] = E(re.sub(r'^\d과 ', '', en))
            else:
                cur[2].append('<div class="ln"><span class="sp">%s</span><span><span class="en">%s</span><span class="ko">%s</span></span></div>' % (E(sp), mark(en, hl), E(ko)))
    close()
    return '<div class="cols">%s</div>' % ''.join(cards)
def body(D, ids, hl=(), cols=True):
    out = []
    for i in ids:
        for r in D[i]['passage']:
            sp, en, ko = (r + ['', '', ''])[:3]
            if sp == '#' or re.fullmatch(r'[❶-❿]', en.strip()): out.append('<div class="lb">%s</div>' % E(en.split(' · ', 1)[-1])); continue
            if ' | ' in en: continue
            out.append('<div class="ln">%s<span><span class="en">%s</span><span class="ko">%s</span></span></div>' % ('<span class="sp">%s</span>' % E(sp) if sp else '', mark(en, hl), E(ko)))
    return '<div class="%s">%s</div>' % ('cols' if cols else '', ''.join(out))
def warn(rows, title='이 표현, 이런 뜻 아니야!'):
    """rows: (번호, 표현, ✘ 흔한 오해, ✔ 진짜 뜻)"""
    return '<div style="break-inside:avoid"><h2>%s</h2><table class="warn"><tr><th style="width:5%%"></th><th style="width:30%%">표현</th><th style="width:28%%">✘ 이렇게 해석하면 틀림</th><th>✔ 진짜 뜻</th></tr>%s</table>' % (title, ''.join('<tr><td class="num">%s</td><td class="e">%s</td><td class="x">%s</td><td class="o">%s</td></tr>' % (n, E(e), x, o) for n, e, x, o in rows)) + '</div>'
def write(rows, title='주요 표현 — 옆에 두 번씩 쓰면서 외우자'):
    return '<h2>%s</h2><table class="wr"><tr><th>표현</th><th>뜻</th><th>1번 쓰기</th><th>2번 쓰기</th></tr>%s</table>' % (title, ''.join('<tr><td class="e">%s</td><td class="k">%s</td><td class="w"></td><td class="w"></td></tr>' % (E(e), k) for e, k in rows))
def fix(rows):
    return '<table><tr><th style="width:42%">✘ 이렇게 쓰면 틀림</th><th style="width:42%">✔ 바른 문장</th><th>이유</th></tr>' + ''.join('<tr><td class="en"><span class="trap">✘</span> %s</td><td class="en"><span class="ok">✔</span> %s</td><td class="mini">%s</td></tr>' % (E(a), b, c) for a, b, c in rows) + '</table>'
def check_hl(D, ids, hl):
    src = ' '.join(r[1] for i in ids for r in D[i]['passage'])
    for ph, n in hl: assert ph in src, 'HL NOT IN TEXT: ' + ph
def render(P, name, foot):
    os.makedirs('/home/claude/out/js2last', exist_ok=True)
    f = '/home/claude/out/js2last/%s' % name
    open(f + '.html', 'w', encoding='utf-8').write('<!doctype html><html><head><meta charset="utf-8"><style>%s</style></head><body>%s</body></html>' % (CSS, ''.join('<div class="pg">%s</div>' % p for p in P)))
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(); pg.goto('file://' + f + '.html'); pg.wait_for_timeout(300)
        pg.pdf(path=f + '.pdf', format='A4', print_background=True, display_header_footer=True, header_template='<div></div>',
               footer_template='<div style="width:100%%;text-align:center;font-size:7.5pt;color:#777">%s · <span class="pageNumber"></span>/<span class="totalPages"></span></div>' % foot, margin={'top': '9mm', 'bottom': '11mm', 'left': '10mm', 'right': '10mm'})
        b.close()
def writeS(D, R, title):
    """핵심 문장: 왼쪽 문장 + 해석(원문 데이터) + 문법 포인트, 오른쪽 넓은 줄 2개"""
    ko = {r[1]: (r + ['', '', ''])[2] for d in D.values() for r in d.get('passage', []) if len(r) > 2}
    rows = []
    for e, k in R:
        if '||' in k: ko[e], k = k.split('||')
        elif e not in ko:
            hit = [x for x in ko if e in x]; assert hit, 'SENT NOT IN TEXT: ' + e; ko[e] = ko[hit[0]]
        rows.append('<tr><td class="e" style="width:44%%">%s<span class="ko">%s</span><span class="ko" style="color:#c2410c">▶ %s</span></td><td style="padding:0"><div style="height:7mm;border-bottom:1px solid #999"></div><div style="height:7mm"></div></td></tr>' % (E(e), E(ko[e]), k))
    return '<h2>%s</h2><table class="wr"><tr><th>문장 · 뜻</th><th>두 번 쓰기</th></tr>%s</table>' % (title, ''.join(rows))
