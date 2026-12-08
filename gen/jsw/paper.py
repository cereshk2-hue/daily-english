# 12/8 공용 시험지 렌더러 (bsw 모양: 학교 시험지 2단, 묶음 지문, 선지·해설)  — paper(M, S, keyp), pdf(M, S, out_prefix)
import re, html
C = '①②③④⑤'
AN = lambda a: ''.join(C[j] for j in a) if isinstance(a, list) else C[a]
CSS = '''@page { size: A4; margin: 10mm 10mm 12mm }
body { font-family: 'Noto Serif CJK KR', 'Noto Serif', serif; color: #1c1b19; font-size: 9.4pt; margin: 0 }
.hd { display: grid; grid-template-columns: 1fr 62mm; border: 1.5px solid #1c1b19 } .hd > div { padding: 2mm 3mm } .hd .t { text-align: center; border-right: 1.5px solid #1c1b19 }
.hd .t b { font-size: 12.5pt; display: block } .hd .t span { font-size: 8.6pt } .info { border: 1px solid #1c1b19; border-top: 0; padding: 1.4mm 3mm; font-size: 8.4pt; margin-bottom: 3mm }
.cols { column-count: 2; column-gap: 6mm; column-rule: 1px solid #1c1b19 }
.grp { margin-bottom: 3mm } .gh { break-after: avoid-column } .gh { font-weight: 700; margin: 0 0 1.5mm } .lb { text-align: center; font-weight: 600; margin: 1.5mm 0 .5mm }
.psg { border: 1px solid #1c1b19; padding: 1.8mm 2.4mm; font-family: 'Liberation Serif', 'Noto Serif CJK KR', serif; line-height: 1.5; text-align: justify; margin-bottom: 1.5mm; break-inside: avoid-column }
.q { break-inside: avoid; margin: 0 0 3.2mm } .qs { font-weight: 400; margin: 0 0 1mm; line-height: 1.45 } .qs b { font-weight: 700 } .s { font-size: 8pt; color: #444 }
.op { font-family: 'Liberation Serif', 'Noto Serif CJK KR', serif; line-height: 1.5 } .op p { margin: .3mm 0 .3mm 0; padding-left: 4mm; text-indent: -4mm }
.op.c2 { display: grid; grid-template-columns: 1fr 1fr } .op.c3 { display: grid; grid-template-columns: 1fr 1fr 1fr } .op.c5 { display: flex; justify-content: space-between; padding-right: 3mm } .op.c5 p, .op.c2 p, .op.c3 p { padding-left: 0; text-indent: 0 }
.gv, .gk { border: 1px solid #1c1b19; padding: 1.4mm 2.4mm; margin: 0 0 1.2mm; line-height: 1.5; font-family: 'Liberation Serif', 'Noto Serif CJK KR', serif } .gk { font-family: 'Noto Serif CJK KR', serif; font-size: 9pt } .gv p, .gk p { margin: 0 }
.bx { border: 1px solid #1c1b19; padding: 0 1mm; white-space: nowrap; font-size: 9pt } .sb { text-decoration: underline; padding: 0 2mm } .sb2 { display: inline-block; width: 12mm; border-bottom: 1px solid #1c1b19 }
.blank { display: inline-block; width: 34mm; border-bottom: 1px solid #1c1b19 } u { text-underline-offset: 2px }
.tb { border-collapse: collapse; font-size: 8.6pt; margin: 1mm 0 } .tb td, .tb th { border: 1px solid #888; padding: .4mm 1.4mm } .dl b { display: inline-block; min-width: 10mm; text-indent: 0 }
.dl { margin: .2mm 0; padding-left: 10mm; text-indent: -10mm } .ab { display: grid; grid-template-columns: 5mm 1fr; margin: .5mm 0; font-family: 'Liberation Serif', 'Noto Serif CJK KR', serif; line-height: 1.4 }
.key { border: 1.5px solid #c2410c; padding: 2mm 3mm; margin-bottom: 3mm; font-weight: 700 } .ex { font-size: 8.4pt; line-height: 1.5; background: #f8fafc; border-left: 3px solid #c2410c; padding: 1.2mm 2mm; margin-top: 1mm } .ex p { margin: .3mm 0 } .ok { color: #15803d; font-weight: 700 }'''
def opts_html(x):
    if x['table'] == 'qa':
        return '<div class="op">' + ''.join('<p class="ab"><span>%s</span><span>%s<br>%s</span></p>' % (C[i], html.escape(o.split('|')[0]), html.escape(o.split('|')[1])) for i, o in enumerate(x['opts'])) + '</div>'
    cls = {1: '', 2: ' c2', 3: ' c3', 5: ' c5'}[x['cols']]
    return '<div class="op%s">%s</div>' % (cls, ''.join('<p>%s %s</p>' % (C[i], o) for i, o in enumerate(x['opts'])))
def paper(M, S, keyp):
    nm = ''
    out, last = [], None
    for k, x in enumerate(S, 1):
        g = x['g']
        if g is not last:
            last = g
            if g['head'] or g['parts']:
                out.append('<div class="grp"><p class="gh">%s</p>%s</div>' % (g['head'], ''.join(('<p class="lb">%s</p>' % lb if lb else '') + '<div class="psg">%s</div>' % p for lb, p in g['parts'])))
        ex = ''
        if keyp:
            ex = '<div class="ex"><p><b>정답 %s</b> · 핵심 %s</p>%s<p>포인트 · %s</p></div>' % (AN(x['ans']), x['core'], ''.join('<p class="%s">%s %s</p>' % ('ok' if i in (x['ans'] if isinstance(x['ans'], list) else [x['ans']]) else '', C[i], v) for i, v in enumerate(x['notes']) if v), x['point'])
        out.append('<div class="q"><p class="qs"><b>%d.</b> %s (%d점)</p>%s%s%s</div>' % (k, x['stem'], x['pts'], x['body'], opts_html(x), ex))
    hd = '<div class="hd"><div class="t"><b>%s%s</b><span>%s</span></div><div><b>%s</b><br>%s ____반 ____번 이름 ________</div></div>' % (M['title'], ' · 정답 및 해설' if keyp else '', M['sub'], M['school'], M['grade'])
    info = '<div class="info">%s</div>' % M['info']
    top = '<div class="key">빠른 정답 ▶ ' + ' · '.join('%d %s' % (k, AN(x['ans'])) for k, x in enumerate(S, 1)) + '</div>' if keyp else ''
    return '<!doctype html><html><head><meta charset="utf-8"><style>%s</style></head><body>%s%s%s<div class="cols">%s</div></body></html>' % (CSS, hd, info, top, ''.join(out))



def pdf(M, S, prefix, footer):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page()
        for keyp, tag in ((False, '시험지'), (True, '정답해설')):
            f = '%s_%s.html' % (prefix, tag); open(f, 'w', encoding='utf-8').write(paper(M, S, keyp))
            pg.goto('file://' + f); pg.wait_for_timeout(400)
            pg.pdf(path='%s_%s.pdf' % (prefix, tag), format='A4', print_background=True, display_header_footer=True, header_template='<div></div>',
                   footer_template='<div style="width:100%%;text-align:center;font-size:8pt">%s · <span class="pageNumber"></span>/<span class="totalPages"></span></div>' % footer, margin={'top': '10mm', 'bottom': '13mm', 'left': '10mm', 'right': '10mm'})
        b.close()
def ex_of(x):
    return '정답 ▶ %s\n핵심 ▶ %s\n선지별 ▶\n%s\n포인트 ▶ %s' % (AN(x['ans']), re.sub('<[^>]+>', '', x['core']), '\n'.join('%s %s' % (C[i], re.sub('<[^>]+>', '', v)) for i, v in enumerate(x['notes']) if v), re.sub('<[^>]+>', '', x['point']))
def emit(path, marker, note, tests):
    import json
    src = open(path, encoding='utf-8').read()
    src = re.sub(r'\n?/\* %s.*?/\* /%s \*/\n?' % (marker, marker), '\n', src, flags=re.S).rstrip('\n') + '\n'
    blk = '/* %s: %s (손으로 고치지 말 것) */\n(function(){var P=window.PKG,N=%s,ids=N.map(function(t){return t.id;});P.tests=(P.tests||[]).filter(function(t){return ids.indexOf(t.id)<0;}).concat(N);})();\n/* /%s */\n' % (marker, note, json.dumps(tests, ensure_ascii=False), marker)
    if '/* JB-NAMES' in src: i = src.index('/* JB-NAMES'); src = src[:i] + blk + src[i:]
    else: src += blk
    open(path, 'w', encoding='utf-8').write(src)
