# 12/7 발산중2 외부지문 T/F 15 × 4지문 — 종이 + OMR(bstf-1~4).  python3 build.py [emit] [pdf]
import json, re, sys, os, html
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); sys.path.insert(0, H + '/../bsw')
import common, items
PTS = [7] * 10 + [6] * 5
for t, x, L in items.P:
    assert len(L) == 15
    for s, b, ko, ev, pt in L: common.chk(ev)
def ex_of(s, b, ko, ev, pt):
    return '정답 ▶ %s\n문장 해석 ▶ %s\n본문 근거 ▶ %s\n포인트 ▶ %s' % ('T ✔ (일치)' if b else 'F ✘ (불일치)', ko, ev, pt or '본문 그대로')
def test_of(k, t, L):
    return {'id': 'bstf-%d' % k, 'kind': 'exam', 'retry': 1, 'title': '실전 OMR · 발산중2 외부지문 T/F %s · 15문항' % t, 'short': '외부지문 T/F %s' % t, 'school': '발산중 2학년', 'minutes': 10,
            'note': '종이로 지문을 읽고 T/F를 골라 입력해요. 사소한 것 말고 내용의 핵심만 물었어요. 일치하면 T, 일치하지 않으면 F.',
            'items': [{'n': i, 'src': '외부지문 %s' % t, 'stem': '글의 내용과 일치하면 T, 일치하지 <u>않으면</u> F', 'body': '<p>%s</p>' % html.escape(s), 'opts': ['T', 'F'], 'en': True,
                       'ans': 0 if b else 1, 'ex': ex_of(s, b, ko, ev, pt), 'ctx': '', 'pts': PTS[i - 1], 'words': [], 'kos': []} for i, (s, b, ko, ev, pt) in enumerate(L, 1)]}
TESTS = [test_of(k, t, L) for k, (t, x, L) in enumerate(items.P, 1)]
for T in TESTS: assert sum(i['pts'] for i in T['items']) == 100
PATH = '/home/claude/proj/data/m2-visang-hwang-L7.js'
if 'emit' in sys.argv:
    src = open(PATH, encoding='utf-8').read()
    src = re.sub(r'\n?/\* BSTF-TESTS.*?/\* /BSTF-TESTS \*/\n?', '\n', src, flags=re.S).rstrip('\n') + '\n'
    blk = '/* BSTF-TESTS: 12/7 외부지문 T/F 15×4 (gen/bstf/build.py · 손으로 고치지 말 것) */\n(function(){var P=window.PKG,N=%s,ids=N.map(function(t){return t.id;});P.tests=(P.tests||[]).filter(function(t){return ids.indexOf(t.id)<0;}).concat(N);})();\n/* /BSTF-TESTS */\n' % json.dumps(TESTS, ensure_ascii=False)
    if '/* JB-NAMES' in src: i = src.index('/* JB-NAMES'); src = src[:i] + blk + src[i:]
    else: src += blk
    open(PATH, 'w', encoding='utf-8').write(src); print('emit ok')
CSS = '''@page { size: A4; margin: 11mm 12mm 13mm }
body { font-family: 'Noto Serif CJK KR', serif; color: #1c1b19; font-size: 9.6pt; margin: 0 }
.pg { page-break-after: always } .pg:last-child { page-break-after: auto }
.hd { display: flex; justify-content: space-between; align-items: flex-end; border-bottom: 2px solid #1c1b19; padding-bottom: 1.5mm; margin-bottom: 2.5mm }
.hd b { font-size: 13pt } .hd span { font-size: 8.6pt }
.psg { border: 1px solid #1c1b19; padding: 2.4mm 3mm; font-family: 'Liberation Serif', 'Noto Serif CJK KR', serif; font-size: 10.2pt; line-height: 1.55; text-align: justify; margin-bottom: 3mm }
table { width: 100%; border-collapse: collapse; font-family: 'Liberation Serif', 'Noto Serif CJK KR', serif }
td { border-bottom: 1px solid #c9c4b8; padding: 1.5mm 1.5mm; vertical-align: top; line-height: 1.4 } td.n { width: 7mm; font-weight: 700 } td.tf { width: 22mm; text-align: center; white-space: nowrap; font-family: 'Noto Serif CJK KR', serif }
.bx { display: inline-block; border: 1px solid #1c1b19; width: 7mm; text-align: center; margin: 0 .6mm }
.dir { font-weight: 700; margin: 0 0 1.5mm } .ko { font-family: 'Noto Serif CJK KR', serif; font-size: 8.4pt; color: #444 } .ev { font-size: 8.4pt; color: #9a3412 }
.k td { padding: .7mm 1.2mm; font-size: 8.9pt; line-height: 1.3 } .k .ko, .k .ev { font-size: 7.8pt } .k .hd b { font-size: 11.5pt }
.ok { color: #15803d; font-weight: 700 } .ng { color: #b91c1c; font-weight: 700 } .key { border: 1.5px solid #c2410c; padding: 1.5mm 2.5mm; margin-bottom: 2.5mm; font-weight: 700; font-size: 9pt }'''
def page(k, t, x, L, keyp):
    rows = []
    for i, (s, b, ko, ev, pt) in enumerate(L, 1):
        if keyp:
            rows.append('<tr><td class="n">%d</td><td>%s<div class="ko">%s</div><div class="ev">근거 ▶ %s%s</div></td><td class="tf"><span class="%s">%s</span></td></tr>'
                        % (i, html.escape(s), ko, html.escape(ev), (' · ' + pt) if pt and not b else '', 'ok' if b else 'ng', 'T' if b else 'F'))
        else:
            rows.append('<tr><td class="n">%d</td><td>%s</td><td class="tf"><span class="bx">T</span><span class="bx">F</span></td></tr>' % (i, html.escape(s)))
    key = '<div class="key">빠른 정답 ▶ %s</div>' % ' '.join('%d %s' % (i, 'T' if b else 'F') for i, (s, b, *_) in enumerate(L, 1)) if keyp else ''
    return ('<div class="pg%s"><div class="hd"><b>외부지문 T/F %s%s</b><span>%s</span></div>%s<div class="psg">%s</div>%s<table>%s</table></div>'
            % (' k' if keyp else '', t, ' · 정답과 근거' if keyp else '', '발산중 2학년 · 기말 대비' if keyp else '발산중 2학년 · 2학기 기말 대비 · ____반 ____번 이름 ________', key, '' if keyp else html.escape(getattr(common, x)), '' if keyp else '<p class="dir">글의 내용과 일치하면 T, 일치하지 않으면 F에 표시하시오. (OMR 답안: T = ①, F = ②)</p>', ''.join(rows)))
OUT = '/home/claude/out/bstf'
if 'pdf' in sys.argv or 'html' in sys.argv:
    os.makedirs(OUT, exist_ok=True)
    for keyp in (0, 1):
        open('%s/tf_%d.html' % (OUT, keyp), 'w', encoding='utf-8').write('<!doctype html><html><head><meta charset="utf-8"><style>%s</style></head><body>%s</body></html>' % (CSS, ''.join(page(k, t, x, L, keyp) for k, (t, x, L) in enumerate(items.P, 1))))
if 'pdf' in sys.argv:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page()
        for keyp, tag in ((0, '문제'), (1, '정답과_근거')):
            pg.goto('file://%s/tf_%d.html' % (OUT, keyp)); pg.wait_for_timeout(400)
            pg.pdf(path='%s/발산중2_외부지문_TF_15x4_%s.pdf' % (OUT, tag), format='A4', print_background=True, display_header_footer=True, header_template='<div></div>',
                   footer_template='<div style="width:100%;text-align:center;font-size:8pt">발산중2 외부지문 T/F · <span class="pageNumber"></span>/<span class="totalPages"></span></div>', margin={'top': '11mm', 'bottom': '13mm', 'left': '12mm', 'right': '12mm'})
        b.close()
    print('pdf ok')
