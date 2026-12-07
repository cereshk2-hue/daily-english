# 12/7 발산중2 기말 전날 Wrap-up 30문항 × 2회 — 종이 + OMR (서술형 없음).  python3 build.py [emit] [html] [pdf]
import json, re, sys, os, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import C
import items1, items2
AN = lambda a: C[a]
SETS = [('bsw-1', '1회', items1.S), ('bsw-2', '2회', items2.S)]
for tid, nm, S in SETS:
    k = [x['ans'] for x in S]
    assert len(S) == 30 and sum(x['pts'] for x in S) == 100 and not any(k[i] == k[i + 1] for i in range(29)), tid
    print(tid, ' '.join(C[a] for a in k), [k.count(j) for j in range(5)])
def ex_of(x):
    return '정답 ▶ %s\n핵심 ▶ %s\n선지별 ▶\n%s\n포인트 ▶ %s' % (C[x['ans']], re.sub('<[^>]+>', '', x['core']), '\n'.join('%s %s' % (C[i], re.sub('<[^>]+>', '', v)) for i, v in enumerate(x['notes']) if v), re.sub('<[^>]+>', '', x['point']))
def test_of(tid, nm, S):
    return {'id': tid, 'kind': 'exam', 'retry': 1, 'title': '실전 OMR · 발산중2 기말 Wrap-up %s (7·8과 대화문·본문 + 외부지문 1~4) · 30문항' % nm, 'short': '기말 Wrap-up %s (시험지 모양 30문항)' % nm,
            'school': '발산중 2학년', 'minutes': 45,
            'note': '종이 시험지로 풀고 여기엔 답만 입력해요. 시험 전날 마무리용: 대화문·본문·외부지문 4개(삽입·순서 포함)·문법을 학교 시험지처럼 섞었어요. 3점 20문항 + 4점 10문항.',
            'items': [{'n': k, 'src': '', 'stem': '%d번 (%d점)' % (k, x['pts']), 'body': '', 'opts': list(C), 'en': False, 'ans': x['ans'], 'ex': ex_of(x), 'ctx': '', 'pts': x['pts'], 'words': [], 'kos': []} for k, x in enumerate(S, 1)]}
PATH = '/home/claude/proj/data/m2-visang-hwang-L7.js'
if 'emit' in sys.argv:
    src = open(PATH, encoding='utf-8').read()
    src = re.sub(r'\n?/\* BSW-TESTS.*?/\* /BSW-TESTS \*/\n?', '\n', src, flags=re.S).rstrip('\n') + '\n'
    blk = '/* BSW-TESTS: 12/7 발산중2 기말 전날 Wrap-up 30문항 1·2회 (gen/bsw/build.py · 손으로 고치지 말 것) */\n(function(){var P=window.PKG,N=%s,ids=N.map(function(t){return t.id;});P.tests=(P.tests||[]).filter(function(t){return ids.indexOf(t.id)<0;}).concat(N);})();\n/* /BSW-TESTS */\n' % json.dumps([test_of(*s) for s in SETS], ensure_ascii=False)
    if '/* JB-NAMES' in src: i = src.index('/* JB-NAMES'); src = src[:i] + blk + src[i:]
    else: src += blk
    open(PATH, 'w', encoding='utf-8').write(src); print('emit ok')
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
.dl { margin: .2mm 0; padding-left: 4mm; text-indent: -4mm } .ab { display: grid; grid-template-columns: 5mm 1fr; margin: .5mm 0; font-family: 'Liberation Serif', 'Noto Serif CJK KR', serif; line-height: 1.4 }
.key { border: 1.5px solid #c2410c; padding: 2mm 3mm; margin-bottom: 3mm; font-weight: 700 } .ex { font-size: 8.4pt; line-height: 1.5; background: #f8fafc; border-left: 3px solid #c2410c; padding: 1.2mm 2mm; margin-top: 1mm } .ex p { margin: .3mm 0 } .ok { color: #15803d; font-weight: 700 }'''
def opts_html(x):
    if x['table'] == 'qa':
        return '<div class="op">' + ''.join('<p class="ab"><span>%s</span><span>%s<br>%s</span></p>' % (C[i], html.escape(o.split('|')[0]), html.escape(o.split('|')[1])) for i, o in enumerate(x['opts'])) + '</div>'
    cls = {1: '', 2: ' c2', 3: ' c3', 5: ' c5'}[x['cols']]
    return '<div class="op%s">%s</div>' % (cls, ''.join('<p>%s %s</p>' % (C[i], o) for i, o in enumerate(x['opts'])))
def paper(sid, nm, S, keyp):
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
    hd = '<div class="hd"><div class="t"><b>2학기 기말고사 대비 Wrap-up %s%s</b><span>영어과 2학년 · 비상(황종배) 7·8과 대화문·본문 + 외부지문 1~4</span></div><div><b>발산중학교</b><br>2학년 ____반 ____번 이름 ________</div></div>' % (nm, ' · 정답 및 해설' if keyp else '')
    info = '<div class="info">○ 총 30문항 : 선택형 30문항 (3점 20문항 · 4점 10문항 = 100점, 서술형 없음) &nbsp;○ 시간 45분 &nbsp;○ OMR 답안지에 표기하시오.</div>'
    top = '<div class="key">빠른 정답 ▶ ' + ' · '.join('%d %s' % (k, AN(x['ans'])) for k, x in enumerate(S, 1)) + '</div>' if keyp else ''
    return '<!doctype html><html><head><meta charset="utf-8"><style>%s</style></head><body>%s%s%s<div class="cols">%s</div></body></html>' % (CSS, hd, info, top, ''.join(out))


OUT = '/home/claude/out/bsw'
if 'pdf' in sys.argv or 'html' in sys.argv:
    os.makedirs(OUT, exist_ok=True)
    for tid, nm, S in SETS:
        for keyp in (False, True): open('%s/%s_%d.html' % (OUT, tid, keyp), 'w', encoding='utf-8').write(paper(tid, ' ' + nm, S, keyp))
if 'pdf' in sys.argv:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page()
        for tid, nm, S in SETS:
            for keyp, tag in ((False, '시험지'), (True, '정답해설')):
                pg.goto('file://%s/%s_%d.html' % (OUT, tid, keyp)); pg.wait_for_timeout(500)
                pg.pdf(path='%s/발산중2_기말_Wrap-up_%s_%s.pdf' % (OUT, nm, tag), format='A4', print_background=True, display_header_footer=True, header_template='<div></div>',
                       footer_template='<div style="width:100%%;text-align:center;font-size:8pt">발산중2 기말 Wrap-up %s · <span class="pageNumber"></span>/<span class="totalPages"></span></div>' % nm, margin={'top': '10mm', 'bottom': '13mm', 'left': '10mm', 'right': '10mm'})
        b.close()
    print('pdf ok')
