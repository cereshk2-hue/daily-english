# 대진고2 2학기 2차(기말) 대비 실전 모의고사 1~5회 — 앱 OMR(실전기출 탭, id djfin1~5) + A4 시험지 HTML/PDF
#  python3 build.py            : 검사만
#  python3 build.py emit       : h2-ne-oh-L3 /* DJFIN-TESTS */ 블록(맨 끝)에 씀
#  python3 build.py html       : /home/claude/work/djfin/*.html (pdf.py로 PDF)
import sys, json, re, html, importlib, os
sys.path.insert(0, '/home/claude/srcrepo/gen/djfin')
from xcommon import C, PTS, WPTS
DATA = '/home/claude/proj/data/h2-ne-oh-L3.js'
import vxswap
# 해설·선지가 원래 낱말을 직접 인용하는 곳은 바꾸지 않음(해설과 지문이 어긋나지 않게)
SK = {1: {'4과 ❷': ('address',)}, 2: {'3과 ❼': ('ultimately', 'flawless', 'argue', 'weigh'), '4과 ❻': ('neighboring',), '4과 ❸': ('prohibit',), '3과 ❻': ('select',)},
      3: {'4과 ❸': ('disassemble', 'prohibit'), '3과 ❻❼': ('ultimately',)}, 4: {'3과 ❷❸': ('conflict', 'vote'), '4과 ❼': ('limit',), '3과 ❹❺': ('matter',)},
      5: {'4과 ❶❷': ('reasonable', 'hazard', 'toxic'), '3과 ❸': ('preference',)}}
REP = {}
SETS = []
for n in range(1, 6):
    if os.path.exists('/home/claude/srcrepo/gen/djfin/set%d.py' % n):
        m = importlib.import_module('set%d' % n)
        REP[n] = vxswap.apply(m.I, SK[n])   # 12/1 교과서 지문 전체에 어휘 프린트 유의어 적용
        SETS.append((n, m.I, m.KEY))
def strip(s): return re.sub(r'<[^>]+>', '', s)
def app_test(n, I):
    its = []; k = 0; w = 0
    for x in I:
        if x['t'] == 'mc':
            its.append({'n': k + 1, 'src': x['src'], 'stem': '%d번' % (k + 1), 'body': '', 'opts': list(C), 'en': False, 'ans': x['ans'], 'ex': x['ex'], 'ctx': '', 'pts': PTS[k], 'words': [], 'kos': []}); k += 1
        elif x['t'] == 'write':
            bl = []
            for b in x['blanks']:
                d = {'label': b['label'], 'pts': b['pts'], 'ans': b['ans'], 'chk': b['chk']}
                if b['review']: d['review'] = True
                bl.append(d)
            its.append({'kind': 'write', 'n': '논술형 %d' % (w + 1), 'src': x['src'], 'stem': '논술형 %d' % (w + 1), 'body': '', 'pts': WPTS[w], 'ctx': '', 'blanks': bl, 'model': x['model'], 'ex': x['ex']}); w += 1
    return {'id': 'djfin%d' % n, 'kind': 'exam', 'retry': 1,
            'title': '실전 OMR · 대진고2 2학기 기말 대비 실전 모의고사 %d회 (3·4과 + 10월 모고) · 25문항' % n,
            'short': '실전 모의 %d회' % n, 'school': '대진고 2학년', 'minutes': 50,
            'note': '문제는 종이 시험지(대진고2 기말 대비 실전 모의고사 %d회)로 풀고, 여기엔 답만 입력해요. 선택형 1~20번은 번호를, 논술형 1~5는 영어로 직접 써요. 제출하면 틀린 번호만 알려 주고, 한 번 더 풀어 본 뒤에 정답과 해설이 열려요.' % n,
            'items': its}
TESTS = [app_test(n, I) for n, I, K in SETS]
if 'swaps' in sys.argv:
    for n in REP:
        print('== %d회' % n, sum(len(r[3]) for r in REP[n]), '곳')
        for idx, t, src, log in REP[n]: print('  ', src, ', '.join('%s→%s' % (l[1], l[2]) for l in log))
for t in TESTS:
    mc = [i for i in t['items'] if 'kind' not in i]; ws = [i for i in t['items'] if 'kind' in i]
    assert len(mc) == 20 and len(ws) == 5
    assert abs(sum(i['pts'] for i in t['items']) - 100) < 1e-9
    print(t['id'], ''.join(C[i['ans']] for i in mc), [C.count(c) for c in C], [sum(1 for i in mc if i['ans'] == j) for j in range(5)])

EXSUB = '대진고 1차 시험과 <b>같은 형식</b>(선택형 20 + 논술형 5)으로 만든 기말 대비 실전 모의고사예요. 교과서 3·4과와 10월 모고 지문을 학교 어휘 프린트의 유의어·반의어로 바꿔 새로 냈어요. <b>종이 시험지로 50분</b> 동안 풀고, 여기에는 <b>답만</b> 입력해요. <b>처음 제출한 점수</b>가 선생님께 전달되고, 틀린 번호를 한 번 더 풀면 친절한 해설이 열려요.'
if 'emit' in sys.argv:
    src = open(DATA, encoding='utf-8').read()
    src = re.sub(r'/\* DJFIN-TESTS.*?/\* /DJFIN-TESTS \*/\n?', '', src, flags=re.S)
    ids = [t['id'] for t in TESTS]
    src = src.rstrip('\n') + '\n/* DJFIN-TESTS: 기말 대비 실전 모의고사 (gen/djfin/build.py 로 만듦 · 손으로 고치지 말 것) */\nwindow.PKG.examTitle = %s;\nwindow.PKG.examSub = %s;\nwindow.PKG.tests = (window.PKG.tests || []).filter(function (t) { return %s.indexOf(t.id) < 0; }).concat(%s);\n/* /DJFIN-TESTS */\n' % (json.dumps('실전 모의고사'), json.dumps(EXSUB, ensure_ascii=False), json.dumps(ids), json.dumps(TESTS, ensure_ascii=False))
    open(DATA, 'w', encoding='utf-8').write(src)
    print('emit', ids)

# ═════════ A4 시험지 ═════════
CSS = '''<style>
@page { size: A4; margin: 11mm 11mm 13mm }
* { box-sizing: border-box }
body { font-family: 'Noto Serif KR', 'Nanum Myeongjo', serif; font-size: 9.3pt; line-height: 1.5; color: #111; margin: 0 }
.sans, .hdr, .stem, .opts, .cond, .wb, .ban, .gl { font-family: 'Noto Sans KR', 'Malgun Gothic', sans-serif }
.cr { border: 1.5px solid #111; font-size: 7.6pt; padding: 3px 6px; margin-bottom: 5px; font-family: 'Noto Sans KR', sans-serif; font-weight: 700 }
table.hdr { width: 100%; border-collapse: collapse; margin-bottom: 7px; font-size: 9pt }
table.hdr td { border: 1.2px solid #111; padding: 4px 6px; vertical-align: middle }
table.hdr .k { background: #e6e6e6; font-weight: 700; text-align: center; width: 13% }
table.hdr .tt { text-align: center; font-weight: 800; font-size: 11.5pt; line-height: 1.35 }
table.hdr .tt small { display: block; font-weight: 500; font-size: 8.5pt }
.cols { column-count: 2; column-gap: 7mm; column-rule: 1px solid #111; column-fill: auto }
.gl { font-weight: 700; margin: 0 0 3px; font-size: 9pt }
.pass { text-align: justify; margin: 0 0 9px }
.pass p { margin: 0 0 3px; text-indent: .8em }
.q { margin: 0 0 11px } .stem { break-after: avoid } .opts, .wb, .cond { break-inside: avoid } .opts { break-before: avoid }
.stem { margin: 0 0 4px; padding-left: 2.2em; text-indent: -2.2em; font-size: 9pt; font-weight: 500 }
.no { display: inline-block; background: #111; color: #fff; font-weight: 800; padding: 0 5px; margin-right: 3px; text-indent: 0 }
.pt { display: inline-block; border: 1px solid #111; font-size: 7.6pt; padding: 0 3px; margin-right: 5px; text-indent: 0 }
.sbox { border: 1px solid #444; padding: 5px 7px; margin: 0 0 5px; text-align: justify }
.sbox p { margin: 0 0 2px }
.opts { margin: 2px 0 0; padding: 0; list-style: none; font-family: 'Noto Serif', 'Noto Serif KR', serif; font-size: 9pt }
.opts li { padding-left: 1.3em; text-indent: -1.3em; margin: 1px 0 }
.opts.row { display: flex; justify-content: space-between; padding: 0 6px }
.opts.grid { display: grid; grid-template-columns: 1fr 1fr; column-gap: 8px }
.ko { font-family: 'Noto Sans KR', sans-serif; font-size: 8.8pt }
.cond { border: 1px solid #444; padding: 4px 7px; font-size: 8pt; margin: 0 0 5px; line-height: 1.45 }
.wb { font-size: 8.6pt; margin: 2px 0 0 }
.wb div { border-bottom: 1px solid #111; height: 1.75em; margin: 0 0 2px; padding-top: 2px }
.wb div.s { display: inline-block; width: 31%; margin-right: 2% }
.ban { text-align: center; font-weight: 800; font-size: 11pt; border-top: 2px solid #111; border-bottom: 2px solid #111; padding: 3px 0; margin: 4px 0 7px; break-after: avoid }
.note { border: 1px solid #111; font-size: 8pt; padding: 4px 7px; margin: 0 0 8px; font-family: 'Noto Sans KR', sans-serif }
.end { text-align: center; font-family: 'Noto Sans KR', sans-serif; font-weight: 700; margin-top: 8px }
u { text-underline-offset: 2px }
</style>'''
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;800&family=Noto+Serif+KR:wght@400;700&family=Noto+Serif:ital,wght@0,400;0,700;1,400&display=swap" rel="stylesheet">'
def opts_html(o):
    if o == list(C): return '<ul class="opts row">%s</ul>' % ''.join('<li>%s</li>' % c for c in C)
    ko = any(re.search('[가-힣]', s) for s in o)
    cls = 'grid' if max(len(strip(s)) for s in o) <= 30 and not ko else ''
    return '<ul class="opts %s%s">%s</ul>' % (cls, ' ko' if ko else '', ''.join('<li>%s %s</li>' % (C[i], s) for i, s in enumerate(o)))
def paper(n, I):
    q = []; k = 0; w = 0; banner = False
    for x in I:
        if x['t'] == 'group':
            q.append('<div class="pass"><p class="gl">%s</p>%s</div>' % (x['label'], x['body']))
        elif x['t'] == 'mc':
            q.append('<div class="q"><p class="stem"><span class="no">%d</span><span class="pt">%.1f</span>%s</p>%s%s</div>' % (k + 1, PTS[k], x['stem'], x['body'], opts_html(x['opts']))); k += 1
        else:
            if not banner:
                q.append('<div class="ban">논술형 문제</div><div class="note">※ 검정(또는 파랑) 볼펜으로 작성하되, 글씨는 잘 알아볼 수 있도록 정자로 쓰시오. ※ 각 문항별 부분점수가 있습니다.</div>'); banner = True
            bl = x['blanks']
            if len(bl) == 1 and not bl[0]['label']: lines = '<div></div><div></div>'
            elif all(len(b['ans'][0]) < 20 for b in bl): lines = ''.join('<div class="s">%s</div>' % b['label'] for b in bl)
            else: lines = ''.join('<div>%s</div><div></div>' % b['label'] for b in bl)
            q.append('<div class="q"><p class="stem"><span class="no">논술형 %d</span><span class="pt">%.1f</span>%s</p>%s<div class="cond">%s</div><div class="wb">%s</div></div>' % (w + 1, WPTS[w], x['stem'], x['body'], x['cond'], lines)); w += 1
    hdr = ('<div class="cr">본 시험지는 데일리 영어 학습용 실전 대비 자료입니다. 교과서 본문과 모의고사 지문을 학교 어휘 프린트의 유의어·반의어로 바꿔 새로 출제했습니다.</div>'
           '<table class="hdr"><tr><td class="k">과 목 명</td><td>영어Ⅱ</td><td class="tt" rowspan="3">제2학기 2차 정기시험 대비<br>실전 모의고사 %d회<small>능률(오선영) 3·4과 + 2026 10월 고2 학평 20~24·29~42번</small></td><td class="k">학년·반</td><td>2학년 &nbsp;&nbsp;&nbsp;반</td></tr>'
           '<tr><td class="k">배점 기준</td><td>선택형 75점(20문항)<br>논술형 25점(5문항)</td><td class="k">번호</td><td></td></tr>'
           '<tr><td class="k">시험 시간</td><td>50분 · 총점 100점</td><td class="k">이름</td><td></td></tr></table>') % n
    return ('<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>대진고2 기말 대비 실전 모의고사 %d회</title>%s%s</head><body>' % (n, FONTS, CSS) +
            hdr + '<div class="cols">' + ''.join(q) + '<p class="end">◑ 끝. 수고하셨습니다. 답은 데일리 영어 앱 ‘실전 모의고사’ 탭 OMR에 입력하세요. ◐</p></div></body></html>')
def keyhtml():
    rows = []
    for n, I, K in SETS:
        mcs = [x for x in I if x['t'] == 'mc']; ws = [x for x in I if x['t'] == 'write']
        rows.append('<h3>실전 모의고사 %d회</h3><table class="key"><tr>%s</tr><tr>%s</tr><tr>%s</tr><tr>%s</tr></table>' % (n,
            ''.join('<td>%d</td>' % (i + 1) for i in range(10)), ''.join('<td>%s</td>' % C[x['ans']] for x in mcs[:10]),
            ''.join('<td>%d</td>' % (i + 11) for i in range(10)), ''.join('<td>%s</td>' % C[x['ans']] for x in mcs[10:])) +
            ''.join('<p class="w"><b>논술형 %d</b> %s</p>' % (i + 1, html.escape(w['model'])) for i, w in enumerate(ws)))
    css = '<style>@page{size:A4;margin:12mm} body{font-family:"Noto Sans KR",sans-serif;font-size:9pt} h1{font-size:14pt;margin:0 0 6px} h3{font-size:10pt;margin:10px 0 3px;border-bottom:1.5px solid #111} table.key{border-collapse:collapse;width:100%;text-align:center} .key td{border:1px solid #888;padding:2px} .key tr:nth-child(odd) td{background:#eee;font-weight:700} p.w{margin:2px 0;font-size:8.6pt}</style>'
    return '<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>정답표</title>%s%s</head><body><h1>대진고2 기말 대비 실전 모의고사 정답표 (선생님용)</h1><p>배점: 선택형 3.6~3.9점(문항 번호 옆 표시) · 논술형 5·4·5·5·6점. 자세한 해설은 앱 OMR 제출 후(한 번 더 풀기 뒤) 문항별로 열려요.</p>%s</body></html>' % (FONTS, css, ''.join(rows))
if 'html' in sys.argv:
    os.makedirs('/home/claude/work/djfin', exist_ok=True)
    for n, I, K in SETS: open('/home/claude/work/djfin/set%d.html' % n, 'w').write(paper(n, I))
    open('/home/claude/work/djfin/key.html', 'w').write(keyhtml())
    print('html', len(SETS))
