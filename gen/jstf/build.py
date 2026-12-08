# 12/8 중산중1·2 T/F (대화문 포함) — 종이 + OMR.  python3 build.py [emit] [pdf]
import json, re, sys, os, html, subprocess
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import items1, items2, items3
UNITS = [('m1-donga-yoon-L6', 'jtf1', '중산중1', '중산중 1학년', items1.SETS), ('m2-donga-yoon-L7', 'jtf2', '중산중2', '중산중 2학년', items2.SETS), ('m1-chunjae-so-L6', 'jtf3', '심학중1', '심학중 1학년', items3.SETS)]
def pts(n): b = 100 // n; return [b + 1 if i < 100 - b * n else b for i in range(n)]
def days(U):
    return {d['id']: d for d in json.loads(subprocess.check_output(['node', '-e', "global.window={};require('/home/claude/proj/data/%s.js');process.stdout.write(JSON.stringify(window.PKG.days))" % U]))}
def label(h):
    m = re.search(r'대화 (\d+) · (.*)', h)
    if m: return '[대화 %s] %s' % m.groups()
    m = re.search(r'Listen Up · (.*)', h)
    if m: return '[Listen Up] ' + m.group(1)
    m = re.search(r'Review · Listening (\d) · (.*)', h)
    if m: return '[Review %s] %s' % m.groups()
    m = re.search(r'클립 · (.*)', h)
    if m: return '[Clip] ' + m.group(1)
    if '외부지문' in h: return '[외부지문] 고양국제꽃박람회'
    return h.split(' · ', 1)[-1]
def srcText(D, ids): return re.sub(r'\s+', ' ', ' '.join(r[1] for i in ids for r in D[i]['passage']) + ' ' + ' '.join((r[0] + ' ' + r[1]) for i in ids for r in D[i]['passage']))
def ex_of(s, b, ko, ev, pt): return '정답 ▶ %s\n문장 해석 ▶ %s\n본문 근거 ▶ %s\n포인트 ▶ %s' % ('T ✔ (일치)' if b else 'F ✘ (불일치)', ko, ev, pt or '본문 그대로')
def tests(U, pre, sch, school, SETS, D):
    out = []
    for S in SETS:
        src = srcText(D, S['days']); P = pts(len(S['items']))
        for s, b, ko, ev, pt in S['items']: assert ev in src, (U, S['key'], ev)
        out.append({'id': '%s-%s' % (pre, S['key']), 'kind': 'exam', 'retry': 1, 'title': '실전 OMR · %s T/F %s · %d문항' % (sch, S['title'], len(S['items'])), 'short': 'T/F ' + S['title'].split(' (')[0],
                    'school': school, 'minutes': 10, 'note': '종이로 지문을 읽고 T/F를 골라 입력해요. 사소한 것 말고 내용의 핵심만, 시험처럼 바꿔 말한 문장이에요. 일치하면 T, 일치하지 않으면 F.',
                    'items': [{'n': i, 'src': S['title'], 'stem': '글의 내용과 일치하면 T, 일치하지 <u>않으면</u> F', 'body': '<p>%s</p>' % html.escape(s), 'opts': ['T', 'F'], 'en': True, 'ans': 0 if b else 1,
                               'ex': ex_of(s, b, ko, ev, pt), 'ctx': '', 'pts': P[i - 1], 'words': [], 'kos': []} for i, (s, b, ko, ev, pt) in enumerate(S['items'], 1)]})
    return out
CSS = '''@page { size: A4; margin: 10mm 12mm 12mm }
body { font-family: 'Noto Serif CJK KR', serif; color: #1c1b19; font-size: 9.5pt; margin: 0 }
.hd { display: flex; justify-content: space-between; align-items: flex-end; border-bottom: 2px solid #1c1b19; padding-bottom: 1.5mm; margin-bottom: 2.5mm } .hd b { font-size: 12.5pt } .hd span { font-size: 8.4pt }
.psg { border: 1px solid #1c1b19; padding: 2.2mm 3mm; font-family: 'Liberation Serif', 'Noto Serif CJK KR', serif; font-size: 9.9pt; line-height: 1.45; margin-bottom: 2.5mm; columns: 2; column-gap: 6mm }
.psg.one { columns: 1 } .psg p { margin: 0 0 .6mm } .psg .lb { font-family: 'Noto Serif CJK KR', serif; font-weight: 700; font-size: 8.6pt; margin-top: 1.6mm; break-after: avoid } .psg .sp { font-weight: 700; display: inline-block; min-width: 9mm }
.psg table { border-collapse: collapse; font-size: 8.8pt; margin-top: 1mm } .psg td { border: 1px solid #999; padding: .4mm 1.2mm }
table.st { width: 100%; border-collapse: collapse; font-family: 'Liberation Serif', 'Noto Serif CJK KR', serif }
table.st td { border-bottom: 1px solid #c9c4b8; padding: 1.3mm 1.5mm; vertical-align: top; line-height: 1.38 } td.n { width: 7mm; font-weight: 700 } td.tf { width: 22mm; text-align: center; white-space: nowrap; font-family: 'Noto Serif CJK KR', serif }
.bx { display: inline-block; border: 1px solid #1c1b19; width: 7mm; text-align: center; margin: 0 .6mm } .dir { font-weight: 700; margin: 0 0 1.2mm }
.ko { font-size: 8pt; color: #444; font-family: 'Noto Serif CJK KR', serif } .ev { font-size: 8pt; color: #9a3412 } .ok { color: #15803d; font-weight: 700 } .ng { color: #b91c1c; font-weight: 700 }
.k table.st td { padding: .7mm 1.2mm; font-size: 8.8pt; line-height: 1.28 } .key { border: 1.5px solid #c2410c; padding: 1.3mm 2.5mm; margin-bottom: 2mm; font-weight: 700; font-size: 8.8pt }'''
def psg_html(D, ids):
    h = []; long = sum(len(r[1].split()) for i in ids for r in D[i]['passage']) > 230
    for i in ids:
        for sp, tx, *_ in D[i]['passage']:
            if sp == '#': h.append('<p class="lb">%s</p>' % html.escape(label(tx)) if ('대화' in tx or '클립' in tx or 'Listen' in tx or 'Review' in tx or '외부' in tx) else '<p class="lb">%s</p>' % html.escape(tx.split(' · ', 1)[-1]))
            elif ' | ' in tx: h.append('<table><tr>%s</tr></table>' % ''.join('<td>%s</td>' % html.escape(c) for c in tx.split(' | ')))
            elif re.fullmatch(r'[❶-❿]', tx.strip()): h.append('<p class="lb">%s</p>' % tx)
            elif sp: h.append('<p><span class="sp">%s</span>%s</p>' % (html.escape(sp), html.escape(tx)))
            else: h.append('<p>%s</p>' % html.escape(tx))
    return '<div class="psg%s">%s</div>' % ('' if long else ' one', ''.join(h))
def page(sch, S, D, keyp):
    rows = []
    for i, (s, b, ko, ev, pt) in enumerate(S['items'], 1):
        rows.append(('<tr><td class="n">%d</td><td>%s<div class="ko">%s</div><div class="ev">근거 ▶ %s%s</div></td><td class="tf"><span class="%s">%s</span></td></tr>' % (i, html.escape(s), ko, html.escape(ev), (' · ' + pt) if pt and not b else '', 'ok' if b else 'ng', 'TF'[1 - b]))
                    if keyp else '<tr><td class="n">%d</td><td>%s</td><td class="tf"><span class="bx">T</span><span class="bx">F</span></td></tr>' % (i, html.escape(s)))
    key = '<div class="key">빠른 정답 ▶ %s</div>' % ' '.join('%d %s' % (i, 'TF'[1 - b]) for i, (s, b, *_) in enumerate(S['items'], 1)) if keyp else ''
    return ('<div class="%s"><div class="hd"><b>%s T/F · %s%s</b><span>%s</span></div>%s%s%s<table class="st">%s</table></div>'
            % ('k' if keyp else '', sch, html.escape(S['title']), ' · 정답과 근거' if keyp else '', '2학기 기말 대비' if keyp else '2학기 기말 대비 · ____반 ____번 이름 ________', key,
               '' if keyp else psg_html(D, S['days']), '' if keyp else '<p class="dir">글의 내용과 일치하면 T, 일치하지 않으면 F에 표시하시오.</p>', ''.join(rows)))
OUT = '/home/claude/out/jstf'
ALL = []
for U, pre, sch, school, SETS in UNITS:
    D = days(U); T = tests(U, pre, sch, school, SETS, D); ALL.append((U, pre, sch, SETS, D, T))
    for t in T: assert sum(i['pts'] for i in t['items']) == 100
    print(U, [(t['id'], len(t['items'])) for t in T])
if 'emit' in sys.argv:
    for U, pre, sch, SETS, D, T in ALL:
        P = '/home/claude/proj/data/%s.js' % U; src = open(P, encoding='utf-8').read()
        src = re.sub(r'\n?/\* JSTF-TESTS.*?/\* /JSTF-TESTS \*/\n?', '\n', src, flags=re.S).rstrip('\n') + '\n'
        blk = '/* JSTF-TESTS: 12/8 %s T/F 대화문·본문 (gen/jstf/build.py · 손으로 고치지 말 것) */\n(function(){var P=window.PKG,N=%s,ids=N.map(function(t){return t.id;});P.tests=(P.tests||[]).filter(function(t){return ids.indexOf(t.id)<0;}).concat(N);})();\n/* /JSTF-TESTS */\n' % (sch, json.dumps(T, ensure_ascii=False))
        if '/* JB-NAMES' in src: i = src.index('/* JB-NAMES'); src = src[:i] + blk + src[i:]
        else: src += blk
        open(P, 'w', encoding='utf-8').write(src)
    print('emit ok')
if 'pdf' in sys.argv:
    from playwright.sync_api import sync_playwright
    from pypdf import PdfWriter, PdfReader
    os.makedirs(OUT + '/each', exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page()
        for U, pre, sch, SETS, D, T in ALL:
            for keyp, tag in ((0, '문제'), (1, '정답과_근거')):
                w = PdfWriter()
                for S in SETS:
                    f = '%s/each/%s-%s-%s' % (OUT, pre, S['key'], 'qa'[keyp])
                    open(f + '.html', 'w', encoding='utf-8').write('<!doctype html><html><head><meta charset="utf-8"><style>%s</style></head><body>%s</body></html>' % (CSS, page(sch, S, D, keyp)))
                    pg.goto('file://' + f + '.html'); pg.wait_for_timeout(250)
                    pg.pdf(path=f + '.pdf', format='A4', print_background=True, display_header_footer=True, header_template='<div></div>',
                           footer_template='<div style="width:100%%;text-align:center;font-size:8pt">%s T/F · <span class="pageNumber"></span>/<span class="totalPages"></span></div>' % sch, margin={'top': '10mm', 'bottom': '12mm', 'left': '12mm', 'right': '12mm'})
                    for pp in PdfReader(f + '.pdf').pages: w.add_page(pp)
                w.write('%s/%s_TF_대화문·본문_%s.pdf' % (OUT, sch, tag))
        b.close()
    print('pdf ok')
